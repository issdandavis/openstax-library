import pypdf, json, glob, re, os
os.chdir('/workspace/openstax-library')
for mp in sorted(glob.glob('books/*/*/meta.json')):
    m=json.load(open(mp))
    r=pypdf.PdfReader('pdfs/'+m['pdf_filename'])
    def flat(o,d=0,acc=None):
        acc=[] if acc is None else acc
        for x in o:
            if isinstance(x,list): flat(x,d+1,acc)
            else:
                try: pg=r.get_destination_page_number(x)+1
                except Exception: pg=None
                acc.append({'level':d,'title':re.sub(r'\s+',' ',str(x.title)).strip(),'page':pg})
        return acc
    try: toc=flat(r.outline)
    except Exception as e: toc=[]
    m['toc']=toc
    m['toc_source']='pdf_outline'
    ch=[t['title'] for t in toc if t['level']==0 and re.match(r'^(chapter|unit|cap[ií]tulo|rozdzia[lł]|unidad)\b',t['title'],re.I)]
    if not ch:
        ch=[t['title'] for t in toc if t['level']<=1 and re.match(r'^(chapter|unit|cap[ií]tulo|rozdzia[lł]|unidad)\b',t['title'],re.I)]
    m['chapters']=ch
    if m['primary_subject']=='Other':
        m['primary_subject']='Social Sciences'
        if 'Social Sciences' not in m['subjects']: m['subjects']=['Social Sciences']+[s for s in m['subjects'] if s!='Other']
    json.dump(m,open(mp,'w'),indent=2,ensure_ascii=False)
    print(m['slug'],len(toc),len(ch))
