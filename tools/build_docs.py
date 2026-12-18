import json,collections,os
os.chdir('/workspace/openstax-library')
c=json.load(open('catalog.json'))
B=c['books']
REPO=c['repo']
NAMES={'math':'Math','science':'Science','computer-science':'Computer Science','business':'Business','social-sciences':'Social Sciences','humanities':'Humanities','nursing':'Nursing','college-success':'College Success','spanish':'Spanish editions (Español)','polish':'Polish editions (Polski)'}
ORDER=list(NAMES)
def mb(n): return f"{n/1e6:.0f} MB"
def row(b):
    if not b['downloaded']:
        return f"| {b['title']} | {b['status']} | — | — | — | [OpenStax]({b['official_web_url']}) | no free PDF |"
    return f"| {b['title']} | {b['status']} | [Markdown]({b['markdown_path']}) | [text]({b['text_path']}) | [PDF ({mb(b['pdf_bytes'])})]({b['pdf_release_url']}) | [OpenStax]({b['official_web_url']}) | {b['license']} |"
HDR="| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |\n|---|---|---|---|---|---|---|"
L=[]
L.append("# OpenStax Library\n")
L.append("Openly licensed OpenStax textbooks (OpenStax is a nonprofit initiative of Rice University), collected for **Issac Davis** (easy reading on phone or GitHub) and for the game **White Hat, Black Tricks** (CampusOS / HarborNet library and course system).\n")
L.append("> **Access for free at https://openstax.org.** Every book here is by OpenStax, Rice University, and stays under its own Creative Commons license. See [ATTRIBUTION.md](ATTRIBUTION.md) and [LICENSE](LICENSE).\n")
dl=[b for b in B if b['downloaded']]
L.append(f"**{len(B)} OpenStax books cataloged · {len(dl)} PDFs downloaded · {len(dl)} extracted to searchable text + Markdown · {len(B)-len(dl)} have no free PDF from OpenStax.**\n")
L.append("## How to use\n")
L.append("- **Read on your phone or in GitHub:** open a book's **Markdown** link below. Each `book.md` starts with the chapter list and has page anchors.\n- **Search:** every book also has a plain `text.txt` (output of `pdftotext`). On a clone: `grep -ril \"quadratic\" books/`.\n- **PDFs:** the original OpenStax PDFs are attached to the [GitHub Releases](%s/releases) (grouped by subject), so cloning stays fast. Raw PDFs are not committed.\n- **Game / code:** load [`catalog.json`](catalog.json). Each entry has `title`, `slug`, `subjects`, `k12_subjects`, `cte_pathways`, `page_count`, `word_count`, `chapters`, `text_path`, `markdown_path`, `official_web_url`, `pdf_release_url`, `license`, and `attribution`. Per-book details (authors, ISBNs, full table of contents from the PDF bookmarks) are in each book's `meta.json`.\n" % REPO)
L.append("Layout: `books/<subject>/<book-slug>/{book.md, text.txt, meta.json}`\n")
L.append("Edition status comes from OpenStax: *live* = current, *retired*/*deprecated* = older editions still offered as free PDFs, *unlisted* = Polish editions linked from openstax.pl.\n")
by=collections.defaultdict(list)
for b in B:
    by[b.get('folder') or ('polish' if b['language']=='pl' else 'other')].append(b)
L.append("## Contents by subject\n")
for f in ORDER:
    if by[f]: L.append(f"- [{NAMES[f]}](#{NAMES[f].lower().replace(' ','-').replace('(','').replace(')','')}) — {sum(x['downloaded'] for x in by[f])} books")
L.append("")
for f in ORDER:
    if not by[f]: continue
    L.append(f"## {NAMES[f]}\n")
    tag={'spanish':'pdfs-spanish-polish','polish':'pdfs-spanish-polish'}.get(f,'pdfs-'+f if f!='college-success' else 'pdfs-college-success-cte')
    L.append(f"PDF release: [{tag}]({REPO}/releases/tag/{tag})\n")
    L.append(HDR)
    for b in sorted(by[f],key=lambda x:(x['status']!='live',x['title'])): L.append(row(b))
    L.append("")
L.append("## K12 / CTE pathways\n")
L.append("Books tagged by OpenStax for K12 and Career & Technical Education ([openstax.org/k12/cte](https://openstax.org/k12/cte)).\n")
path=collections.defaultdict(list)
for b in dl:
    for k in b['k12_subjects']:
        path[(k['category'],k['name'])].append(b)
for (catg,name) in sorted(path):
    L.append(f"### {catg}: {name}\n")
    for b in sorted(path[(catg,name)],key=lambda x:x['title']):
        L.append(f"- [{b['title']}]({b['markdown_path']}) ({b['status']})")
    L.append("")
sk=[b for b in B if not b['downloaded']]
L.append("## Not included\n")
for b in sk: L.append(f"- {b['title']} ({b['status']}{', Polish' if b['language']=='pl' else ''}): {b['skip_reason']}.")
L.append("\n## PDF releases\n")
tags=collections.defaultdict(list)
for b in dl: tags[b['pdf_release_tag']].append(b)
for t in sorted(tags):
    L.append(f"- [{t}]({REPO}/releases/tag/{t}): {len(tags[t])} PDFs, {sum(x['pdf_bytes'] for x in tags[t])/1e9:.2f} GB")
L.append("\n## License & attribution\n\nSee [ATTRIBUTION.md](ATTRIBUTION.md). Most current OpenStax editions are **CC BY-NC-SA 4.0** (noncommercial, share-alike); many older/retired editions and some others are **CC BY 4.0**. The `license` field for each book is authoritative. Access for free at https://openstax.org.\n")
open('README.md','w').write('\n'.join(L))
A=["# Attribution\n","All textbooks in this repository were written and published by **OpenStax**, a nonprofit educational initiative based at **Rice University**.\n","> Access for free at https://openstax.org\n",
"This repository is an unofficial personal collection. It is not endorsed by or affiliated with OpenStax or Rice University. The OpenStax and Rice University names and logos are trademarks and are not covered by the Creative Commons licenses.\n",
"## License note\n",
"OpenStax books are **not all under the same license**. Older editions are generally under **Creative Commons Attribution 4.0 (CC BY 4.0)**. Most current editions were moved to **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 (CC BY-NC-SA 4.0)**, which allows sharing and adaptation for **noncommercial** purposes only, requires attribution, and requires adaptations to use the same license. Each book's license below was taken from the OpenStax catalog and checked against the license statement printed in the PDF.\n",
"- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/\n- CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/\n",
"Extracted text and Markdown files are copies of the textbook content and carry the same license as the source book. If you reuse them, keep the attribution: *Access for free at https://openstax.org*.\n",
"## Books\n","| Book | Authors | License | Official page |\n|---|---|---|---|"]
for b in dl:
    A.append(f"| {b['title']} | {', '.join(b['authors']) or 'OpenStax'} | [{b['license']}]({b['license_url']}) | {b['official_web_url']} |")
A.append("\nSuggested citation format (per OpenStax): *Title*, OpenStax, https://openstax.org/details/books/<slug>.\n")
open('ATTRIBUTION.md','w').write('\n'.join(A))
