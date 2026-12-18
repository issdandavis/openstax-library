import json,glob,os,re,unicodedata,collections
os.chdir('/workspace/openstax-library')
REPO='https://github.com/issdandavis/openstax-library'
def slugify(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode()
    return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
TAG={'math':'pdfs-math','science':'pdfs-science','computer-science':'pdfs-computer-science','business':'pdfs-business',
 'social-sciences':'pdfs-social-sciences','humanities':'pdfs-humanities','nursing':'pdfs-nursing',
 'college-success':'pdfs-college-success-cte','spanish':'pdfs-spanish-polish','polish':'pdfs-spanish-polish'}
metas={}
for p in glob.glob('books/*/*/meta.json'):
    m=json.load(open(p)); m['_dir']=os.path.dirname(p); m['_folder']=p.split('/')[1]; metas[m['slug']]=m
cms=json.load(open('cms_books.json'))['items']
books=[]
for b in cms:
    slug=slugify(b['meta']['slug'])
    m=metas.get(slug)
    lang='es' if b['meta'].get('locale')=='es' else ('pl' if b.get('polish_site_link') else 'en')
    if m:
        folder=m['_folder']; tag=TAG[folder]
        e={'title':m['title'],'slug':slug,'language':lang,'status':m['book_state'],'subjects':m['subjects'],
           'folder':folder,'k12_subjects':m['k12_subjects'],'cte_pathways':m['cte_pathways'],
           'authors':m['authors'],'license':m['license'],'license_url':m['license_url'],
           'isbn_digital':m['isbn_digital'],'isbn_print':m['isbn_print'],'page_count':m['page_count'],'word_count':m['word_count'],
           'chapters':m['chapters'],'text_path':m['text_paths'][0],'markdown_path':(m['markdown_paths'] or [None])[0],
           'meta_path':f"{m['_dir']}/meta.json",'official_web_url':m['official_web_url'],'online_reader_url':m['online_reader_url'],
           'pdf_source_url':m['pdf_source_url'],'pdf_release_tag':tag,
           'pdf_release_url':f"{REPO}/releases/download/{tag}/{slug}.pdf",'pdf_bytes':m['pdf_bytes'],
           'downloaded':True,'attribution':f"{m['title']} by OpenStax, Rice University. Licensed under {m['license']}. Access for free at https://openstax.org."}
    else:
        subs=[s['subject_name'] for s in b.get('book_subjects') or []]
        e={'title':b['title'],'slug':slug,'language':lang,'status':b['book_state'],'subjects':subs,
           'official_web_url':b['meta'].get('html_url'),'polish_site_link':b.get('polish_site_link'),
           'downloaded':False,'skip_reason':'No free PDF download offered by OpenStax (no pdf_url in OpenStax CMS)'}
    books.append(e)
books.sort(key=lambda e:(e['language']!='en',e.get('folder',''),e['title']))
cat={'name':'OpenStax Library','generated':'2026-12-18','source':'https://openstax.org/apps/cms/api/v2/pages/?type=books.Book (OpenStax CMS)',
 'repo':REPO,'note':'Textbooks by OpenStax / Rice University. Each book keeps its own Creative Commons license (CC BY 4.0 or CC BY-NC-SA 4.0, see license field). Access for free at https://openstax.org.',
 'counts':{'cataloged':len(books),'downloaded':sum(x['downloaded'] for x in books)},
 'game_usage':{'project':'White Hat, Black Tricks','systems':['CampusOS library app','HarborNet course/library pages','Harbor State College course catalog'],
   'suggested_fields':['title','subjects','cte_pathways','chapters','text_path','license','attribution']},
 'books':books}
json.dump(cat,open('catalog.json','w'),indent=2,ensure_ascii=False)
print(cat['counts'])
