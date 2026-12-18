import json,subprocess,os,re,unicodedata,concurrent.futures as cf
ROOT='/workspace/openstax-library'
os.chdir(ROOT)
d=json.load(open('cms_books.json'))
def slugify(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode()
    return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
SUBJ_MAP={'Matemáticas':'Math','Ciencia':'Science','Empresarial':'Business'}
POLISH={'Fizyka':'Science','Makroekonomia':'Social Sciences','Mikroekonomia':'Social Sciences','Psychologia':'Social Sciences'}
def lang(b):
    if b['meta'].get('locale')=='es': return 'es'
    if b.get('polish_site_link'): return 'pl'
    return 'en'
def subjects(b):
    s=[]
    for x in b.get('book_subjects') or []:
        n=SUBJ_MAP.get(x['subject_name'],x['subject_name'])
        if n not in s: s.append(n)
    if not s:
        for k,v in POLISH.items():
            if b['title'].startswith(k): s=[v]
    return s or ['Other']
def primary(b,subs):
    # prefer non-cross-listed primary; for multi-subject pick first
    return subs[0]
def k12(b):
    out=[]
    for x in b.get('k12book_subjects') or []:
        e={'category':x['subject_category'],'name':x['subject_name']}
        if e not in out: out.append(e)
    return out
def license_of(b):
    n=b.get('license_name'); v=b.get('license_version') or '4.0'
    if n:
        if 'NonCommercial' in n: return 'CC BY-NC-SA '+v,'https://creativecommons.org/licenses/by-nc-sa/4.0/'
        return 'CC BY '+v,'https://creativecommons.org/licenses/by/4.0/'
    return None,None
def pdf_license(txt):
    head=txt[:20000]
    if re.search(r'Non-?Commercial|BY-NC-SA|NC-SA',head,re.I): return 'CC BY-NC-SA 4.0','https://creativecommons.org/licenses/by-nc-sa/4.0/'
    if re.search(r'Creative Commons\s+Attribution|CC BY',head,re.I): return 'CC BY 4.0','https://creativecommons.org/licenses/by/4.0/'
    return None,None
TOC_HEAD=re.compile(r'^\s*(contents|table of contents|brief contents|índice|contenido|índice de contenido|spis treści|table des matières)\s*$',re.I)
def toc(pages):
    start=None
    for i,p in enumerate(pages[:60]):
        for line in p.splitlines():
            if TOC_HEAD.match(line): start=i;break
        if start is not None: break
    if start is None: return [],None
    entries=[]
    blanks=0
    for p in pages[start:start+40]:
        for raw in p.splitlines():
            line=raw.replace('\f','').strip()
            if not line: continue
            if TOC_HEAD.match(line): continue
            m=re.match(r'^(.*?)\s+(\d{1,4})$',line)
            if m and len(m.group(1))>1:
                t=m.group(1).strip()
                if re.fullmatch(r'\d+',t): continue
                entries.append({'title':t,'page':int(m.group(2))})
            elif re.fullmatch(r'\d{1,2}|Unit \d+|UNIT \d+',line):
                entries.append({'title':line,'page':None,'pending_number':True})
            else:
                # chapter title on its own line following a number
                if entries and entries[-1].get('pending_number'):
                    entries[-1]={'title':entries[-1]['title']+' '+line,'page':None,'pending_number':True}
        if len(entries)>5:
            # stop if page has no numbered entries and looks like body
            pass
    # merge pending numbers with following title lines that have page
    merged=[]
    i=0
    while i<len(entries):
        e=entries[i]
        if e.get('pending_number') and i+1<len(entries):
            nxt=entries[i+1]
            merged.append({'title':e['title']+' '+nxt['title'] if not nxt['title'].startswith(e['title']) else nxt['title'],'page':nxt['page']})
            i+=2; continue
        e.pop('pending_number',None); merged.append(e); i+=1
    # Trim: TOC ends when page numbers stop being monotonic for a while or when we reach Index/Answer
    out=[]
    last=-1
    for e in merged:
        t=e['title']
        if out and re.match(r'^(index|answer key|answers|índice alfabético|skorowidz)\b',t,re.I):
            out.append(e); break
        if e['page'] is not None and e['page']<last-5 and len(out)>10:
            break
        if e['page'] is not None: last=max(last,e['page'])
        out.append(e)
    return out[:600], start
def chapters(toclist):
    ch=[]
    for e in toclist:
        t=e['title']
        if re.match(r'^(\d{1,2}|[IVX]+|Chapter \d+|Unit \d+|Capítulo \d+|Rozdział \d+)\s+\S',t) and not re.match(r'^\d+\.\d+',t):
            ch.append(t)
        elif re.match(r'^(Chapter|Unit|Capítulo|Rozdział)\b',t,re.I):
            ch.append(t)
    return ch
def process(b):
    slug=slugify(b['meta']['slug'])
    pdf=f'pdfs/{slug}.pdf'
    if not os.path.exists(pdf): return None
    subs=subjects(b); prim=primary(b,subs)
    sslug=slugify(prim)
    L=lang(b)
    if L!='en': sslug={'es':'spanish','pl':'polish'}[L]
    outdir=f'books/{sslug}/{slug}'
    os.makedirs(outdir,exist_ok=True)
    txt=subprocess.run(['pdftotext',pdf,'-'],capture_output=True).stdout.decode('utf-8','replace')
    info=subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout
    m=re.search(r'^Pages:\s+(\d+)',info,re.M); pages_n=int(m.group(1)) if m else None
    pages=txt.split('\f')
    toclist,tocstart=toc(pages)
    lic,licurl=license_of(b)
    plic,plicurl=pdf_license(txt)
    if not lic: lic,licurl=plic,plicurl
    authors=[a['value'].get('name') for a in b.get('authors') or [] if a.get('value')]
    words=len(re.findall(r'\S+',txt))
    # write text, split if > 20MB
    paths=[]
    data=txt.encode()
    if len(data)<20_000_000:
        open(f'{outdir}/text.txt','w').write(txt); paths=[f'{outdir}/text.txt']
    else:
        os.makedirs(f'{outdir}/parts',exist_ok=True)
        n=len(pages); step=max(1,n//((len(data)//15_000_000)+1))
        for k in range(0,n,step):
            p=f'{outdir}/parts/part-{k//step+1:02d}.txt'
            open(p,'w').write('\f'.join(pages[k:k+step])); paths.append(p)
    # markdown version with page anchors + headings
    chs=chapters(toclist)
    chset={re.sub(r'\s+',' ',c).strip().lower() for c in chs}
    md=[f'# {b["title"]}\n', f'> {b["title"]} by OpenStax / Rice University. Licensed under {lic}. Access for free at https://openstax.org.\n', f'> Official page: {b["meta"].get("html_url")}\n']
    if chs:
        md.append('\n## Contents (chapters)\n')
        for c in chs: md.append(f'- {c}')
        md.append('')
    for i,p in enumerate(pages):
        md.append(f'\n<a id="pdf-page-{i+1}"></a>\n')
        for line in p.splitlines():
            s=line.strip()
            if s and re.sub(r'\s+',' ',s).lower() in chset:
                md.append(f'\n## {s}\n')
            else:
                md.append(line.rstrip())
    mdtxt='\n'.join(md)
    mdpaths=[]
    if len(mdtxt.encode())<20_000_000:
        open(f'{outdir}/book.md','w').write(mdtxt); mdpaths=[f'{outdir}/book.md']
    meta={'title':b['title'],'slug':slug,'openstax_id':b['id'],'language':L,'authors':authors,
      'subjects':subs,'primary_subject':prim if L=='en' else {'es':'Spanish','pl':'Polish'}[L],
      'k12_subjects':k12(b),'cte_pathways':sorted({e['name'] for e in k12(b) if e['category']=='Career and Technical Education'}),
      'book_state':b['book_state'],'license':lic,'license_url':licurl,'license_from_pdf':plic,
      'isbn_digital':b.get('digital_isbn_13'),'isbn_print':b.get('print_isbn_13'),
      'official_web_url':b['meta'].get('html_url'),'online_reader_url':b.get('webview_rex_link'),
      'pdf_source_url':b.get('pdf_url'),'pdf_filename':slug+'.pdf','pdf_bytes':os.path.getsize(pdf),
      'page_count':pages_n,'word_count':words,'text_paths':paths,'markdown_paths':mdpaths,
      'chapters':chs,'toc':toclist,'description':re.sub('<[^>]+>','',b.get('description') or '')[:1000]}
    json.dump(meta,open(f'{outdir}/meta.json','w'),indent=2,ensure_ascii=False)
    return (slug,sslug,pages_n,words,len(toclist),len(chs),lic,plic)
books=[b for b in d['items'] if b.get('pdf_url')]
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(process,books):
        print(*r,sep=' | ',flush=True)
