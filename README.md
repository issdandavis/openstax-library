# OpenStax Library

Openly licensed OpenStax textbooks (OpenStax is a nonprofit initiative of Rice University), collected for **Issac Davis** (easy reading on phone or GitHub) and for the game **White Hat, Black Tricks** (CampusOS / HarborNet library and course system).

> **Access for free at https://openstax.org.** Every book here is by OpenStax, Rice University, and stays under its own Creative Commons license. See [ATTRIBUTION.md](ATTRIBUTION.md) and [LICENSE](LICENSE).

**130 OpenStax books cataloged · 124 PDFs downloaded · 124 extracted to searchable text + Markdown · 6 have no free PDF from OpenStax.**

## How to use

- **Read on your phone or in GitHub:** open a book's **Markdown** link below. Each `book.md` starts with the chapter list and has page anchors.
- **Search:** every book also has a plain `text.txt` (output of `pdftotext`). On a clone: `grep -ril "quadratic" books/`.
- **PDFs:** the original OpenStax PDFs are attached to the [GitHub Releases](https://github.com/issdandavis/openstax-library/releases) (grouped by subject), so cloning stays fast. Raw PDFs are not committed.
- **Game / code:** load [`catalog.json`](catalog.json). Each entry has `title`, `slug`, `subjects`, `k12_subjects`, `cte_pathways`, `page_count`, `word_count`, `chapters`, `text_path`, `markdown_path`, `official_web_url`, `pdf_release_url`, `license`, and `attribution`. Per-book details (authors, ISBNs, full table of contents from the PDF bookmarks) are in each book's `meta.json`.

Layout: `books/<subject>/<book-slug>/{book.md, text.txt, meta.json}`

Edition status comes from OpenStax: *live* = current, *retired*/*deprecated* = older editions still offered as free PDFs, *unlisted* = Polish editions linked from openstax.pl.

## Contents by subject

- [Math](#math) — 23 books
- [Science](#science) — 24 books
- [Computer Science](#computer-science) — 4 books
- [Business](#business) — 15 books
- [Social Sciences](#social-sciences) — 25 books
- [Humanities](#humanities) — 5 books
- [Nursing](#nursing) — 8 books
- [College Success](#college-success) — 3 books
- [Spanish editions (Español)](#spanish-editions-español) — 11 books
- [Polish editions (Polski)](#polish-editions-polski) — 6 books

## Math

PDF release: [pdfs-math](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-math)

| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |
|---|---|---|---|---|---|---|
| Algebra 1 | live | [Markdown](books/math/algebra-1/book.md) | [text](books/math/algebra-1/text.txt) | [PDF (83 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/algebra-1.pdf) | [OpenStax](https://openstax.org/details/books/algebra-1) | CC BY-NC-SA 4.0 |
| Algebra and Trigonometry 2e | live | [Markdown](books/math/algebra-and-trigonometry-2e/book.md) | [text](books/math/algebra-and-trigonometry-2e/text.txt) | [PDF (116 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/algebra-and-trigonometry-2e.pdf) | [OpenStax](https://openstax.org/details/books/algebra-and-trigonometry-2e) | CC BY-NC-SA 4.0 |
| Calculus Volume 1 | live | [Markdown](books/math/calculus-volume-1/book.md) | [text](books/math/calculus-volume-1/text.txt) | [PDF (52 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/calculus-volume-1.pdf) | [OpenStax](https://openstax.org/details/books/calculus-volume-1) | CC BY-NC-SA 4.0 |
| Calculus Volume 2 | live | [Markdown](books/math/calculus-volume-2/book.md) | [text](books/math/calculus-volume-2/text.txt) | [PDF (47 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/calculus-volume-2.pdf) | [OpenStax](https://openstax.org/details/books/calculus-volume-2) | CC BY-NC-SA 4.0 |
| Calculus Volume 3 | live | [Markdown](books/math/calculus-volume-3/book.md) | [text](books/math/calculus-volume-3/text.txt) | [PDF (79 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/calculus-volume-3.pdf) | [OpenStax](https://openstax.org/details/books/calculus-volume-3) | CC BY-NC-SA 4.0 |
| College Algebra 2e | live | [Markdown](books/math/college-algebra-2e/book.md) | [text](books/math/college-algebra-2e/text.txt) | [PDF (84 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/college-algebra-2e.pdf) | [OpenStax](https://openstax.org/details/books/college-algebra-2e) | CC BY-NC-SA 4.0 |
| College Algebra 2e with Corequisite Support | live | [Markdown](books/math/college-algebra-corequisite-support-2e/book.md) | [text](books/math/college-algebra-corequisite-support-2e/text.txt) | [PDF (91 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/college-algebra-corequisite-support-2e.pdf) | [OpenStax](https://openstax.org/details/books/college-algebra-corequisite-support-2e) | CC BY-NC-SA 4.0 |
| Contemporary Mathematics | live | [Markdown](books/math/contemporary-mathematics/book.md) | [text](books/math/contemporary-mathematics/text.txt) | [PDF (107 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/contemporary-mathematics.pdf) | [OpenStax](https://openstax.org/details/books/contemporary-mathematics) | CC BY-NC-SA 4.0 |
| Elementary Algebra 2e | live | [Markdown](books/math/elementary-algebra-2e/book.md) | [text](books/math/elementary-algebra-2e/text.txt) | [PDF (57 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/elementary-algebra-2e.pdf) | [OpenStax](https://openstax.org/details/books/elementary-algebra-2e) | CC BY-NC-SA 4.0 |
| Intermediate Algebra 2e | live | [Markdown](books/math/intermediate-algebra-2e/book.md) | [text](books/math/intermediate-algebra-2e/text.txt) | [PDF (81 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/intermediate-algebra-2e.pdf) | [OpenStax](https://openstax.org/details/books/intermediate-algebra-2e) | CC BY-NC-SA 4.0 |
| Introductory Statistics 2e | live | [Markdown](books/math/introductory-statistics-2e/book.md) | [text](books/math/introductory-statistics-2e/text.txt) | [PDF (24 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/introductory-statistics-2e.pdf) | [OpenStax](https://openstax.org/details/books/introductory-statistics-2e) | CC BY-NC-SA 4.0 |
| Prealgebra 2e | live | [Markdown](books/math/prealgebra-2e/book.md) | [text](books/math/prealgebra-2e/text.txt) | [PDF (63 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/prealgebra-2e.pdf) | [OpenStax](https://openstax.org/details/books/prealgebra-2e) | CC BY-NC-SA 4.0 |
| Precalculus 2e | live | [Markdown](books/math/precalculus-2e/book.md) | [text](books/math/precalculus-2e/text.txt) | [PDF (114 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/precalculus-2e.pdf) | [OpenStax](https://openstax.org/details/books/precalculus-2e) | CC BY-NC-SA 4.0 |
| Statistics | live | [Markdown](books/math/statistics/book.md) | [text](books/math/statistics/text.txt) | [PDF (31 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/statistics.pdf) | [OpenStax](https://openstax.org/details/books/statistics) | CC BY 4.0 |
| Algebra and Trigonometry | retired | [Markdown](books/math/algebra-and-trigonometry/book.md) | [text](books/math/algebra-and-trigonometry/text.txt) | [PDF (86 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/algebra-and-trigonometry.pdf) | [OpenStax](https://openstax.org/details/books/algebra-and-trigonometry) | CC BY 4.0 |
| College Algebra | retired | [Markdown](books/math/college-algebra/book.md) | [text](books/math/college-algebra/text.txt) | [PDF (57 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/college-algebra.pdf) | [OpenStax](https://openstax.org/details/books/college-algebra) | CC BY 4.0 |
| College Algebra with Corequisite Support | retired | [Markdown](books/math/college-algebra-corequisite-support/book.md) | [text](books/math/college-algebra-corequisite-support/text.txt) | [PDF (89 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/college-algebra-corequisite-support.pdf) | [OpenStax](https://openstax.org/details/books/college-algebra-corequisite-support) | CC BY 4.0 |
| Elementary Algebra | retired | [Markdown](books/math/elementary-algebra/book.md) | [text](books/math/elementary-algebra/text.txt) | [PDF (78 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/elementary-algebra.pdf) | [OpenStax](https://openstax.org/details/books/elementary-algebra) | CC BY 4.0 |
| Intermediate Algebra | retired | [Markdown](books/math/intermediate-algebra/book.md) | [text](books/math/intermediate-algebra/text.txt) | [PDF (66 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/intermediate-algebra.pdf) | [OpenStax](https://openstax.org/details/books/intermediate-algebra) | CC BY 4.0 |
| Introductory Business Statistics | retired | [Markdown](books/math/introductory-business-statistics/book.md) | [text](books/math/introductory-business-statistics/text.txt) | [PDF (24 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/introductory-business-statistics.pdf) | [OpenStax](https://openstax.org/details/books/introductory-business-statistics) | CC BY 4.0 |
| Introductory Statistics | retired | [Markdown](books/math/introductory-statistics/book.md) | [text](books/math/introductory-statistics/text.txt) | [PDF (27 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/introductory-statistics.pdf) | [OpenStax](https://openstax.org/details/books/introductory-statistics) | CC BY 4.0 |
| Prealgebra | retired | [Markdown](books/math/prealgebra/book.md) | [text](books/math/prealgebra/text.txt) | [PDF (56 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/prealgebra.pdf) | [OpenStax](https://openstax.org/details/books/prealgebra) | CC BY 4.0 |
| Precalculus | retired | [Markdown](books/math/precalculus/book.md) | [text](books/math/precalculus/text.txt) | [PDF (86 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-math/precalculus.pdf) | [OpenStax](https://openstax.org/details/books/precalculus) | CC BY 4.0 |

## Science

PDF release: [pdfs-science](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-science)

| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |
|---|---|---|---|---|---|---|
| Additive Manufacturing Essentials | live | [Markdown](books/science/additive-manufacturing-essentials/book.md) | [text](books/science/additive-manufacturing-essentials/text.txt) | [PDF (21 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/additive-manufacturing-essentials.pdf) | [OpenStax](https://openstax.org/details/books/additive-manufacturing-essentials) | CC BY-NC-SA 4.0 |
| Anatomy and Physiology 2e | live | [Markdown](books/science/anatomy-and-physiology-2e/book.md) | [text](books/science/anatomy-and-physiology-2e/text.txt) | [PDF (476 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/anatomy-and-physiology-2e.pdf) | [OpenStax](https://openstax.org/details/books/anatomy-and-physiology-2e) | CC BY-NC-SA 4.0 |
| Astronomy 2e | live | [Markdown](books/science/astronomy-2e/book.md) | [text](books/science/astronomy-2e/text.txt) | [PDF (163 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/astronomy-2e.pdf) | [OpenStax](https://openstax.org/details/books/astronomy-2e) | CC BY-NC-SA 4.0 |
| Biology 2e | live | [Markdown](books/science/biology-2e/book.md) | [text](books/science/biology-2e/text.txt) | [PDF (401 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/biology-2e.pdf) | [OpenStax](https://openstax.org/details/books/biology-2e) | CC BY-NC-SA 4.0 |
| Biology for AP® Courses 2e | live | [Markdown](books/science/biology-ap-courses-2e/book.md) | [text](books/science/biology-ap-courses-2e/text.txt) | [PDF (288 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/biology-ap-courses-2e.pdf) | [OpenStax](https://openstax.org/details/books/biology-ap-courses-2e) | CC BY-NC-SA 4.0 |
| Chemistry 2e | live | [Markdown](books/science/chemistry-2e/book.md) | [text](books/science/chemistry-2e/text.txt) | [PDF (218 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/chemistry-2e.pdf) | [OpenStax](https://openstax.org/details/books/chemistry-2e) | CC BY-NC-SA 4.0 |
| Chemistry: Atoms First 2e | live | [Markdown](books/science/chemistry-atoms-first-2e/book.md) | [text](books/science/chemistry-atoms-first-2e/text.txt) | [PDF (218 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/chemistry-atoms-first-2e.pdf) | [OpenStax](https://openstax.org/details/books/chemistry-atoms-first-2e) | CC BY-NC-SA 4.0 |
| College Physics 2e | live | [Markdown](books/science/college-physics-2e/book.md) | [text](books/science/college-physics-2e/text.txt) | [PDF (263 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/college-physics-2e.pdf) | [OpenStax](https://openstax.org/details/books/college-physics-2e) | CC BY-NC-SA 4.0 |
| College Physics For AP® Courses 2e | live | [Markdown](books/science/college-physics-ap-courses-2e/book.md) | [text](books/science/college-physics-ap-courses-2e/text.txt) | [PDF (267 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/college-physics-ap-courses-2e.pdf) | [OpenStax](https://openstax.org/details/books/college-physics-ap-courses-2e) | CC BY-NC-SA 4.0 |
| Concepts of Biology | live | [Markdown](books/science/concepts-biology/book.md) | [text](books/science/concepts-biology/text.txt) | [PDF (186 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/concepts-biology.pdf) | [OpenStax](https://openstax.org/details/books/concepts-biology) | CC BY-NC-SA 4.0 |
| Microbiology | live | [Markdown](books/science/microbiology/book.md) | [text](books/science/microbiology/text.txt) | [PDF (333 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/microbiology.pdf) | [OpenStax](https://openstax.org/details/books/microbiology) | CC BY-NC-SA 4.0 |
| Organic Chemistry: A Tenth Edition | live | [Markdown](books/science/organic-chemistry/book.md) | [text](books/science/organic-chemistry/text.txt) | [PDF (208 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/organic-chemistry.pdf) | [OpenStax](https://openstax.org/details/books/organic-chemistry) | CC BY-NC-SA 4.0 |
| Physics | live | [Markdown](books/science/physics/book.md) | [text](books/science/physics/text.txt) | [PDF (57 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/physics.pdf) | [OpenStax](https://openstax.org/details/books/physics) | CC BY 4.0 |
| University Physics Volume 1 | live | [Markdown](books/science/university-physics-volume-1/book.md) | [text](books/science/university-physics-volume-1/text.txt) | [PDF (81 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/university-physics-volume-1.pdf) | [OpenStax](https://openstax.org/details/books/university-physics-volume-1) | CC BY-NC-SA 4.0 |
| University Physics Volume 2 | live | [Markdown](books/science/university-physics-volume-2/book.md) | [text](books/science/university-physics-volume-2/text.txt) | [PDF (64 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/university-physics-volume-2.pdf) | [OpenStax](https://openstax.org/details/books/university-physics-volume-2) | CC BY-NC-SA 4.0 |
| University Physics Volume 3 | live | [Markdown](books/science/university-physics-volume-3/book.md) | [text](books/science/university-physics-volume-3/text.txt) | [PDF (53 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/university-physics-volume-3.pdf) | [OpenStax](https://openstax.org/details/books/university-physics-volume-3) | CC BY-NC-SA 4.0 |
| Anatomy and Physiology | retired | [Markdown](books/science/anatomy-and-physiology/book.md) | [text](books/science/anatomy-and-physiology/text.txt) | [PDF (135 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/anatomy-and-physiology.pdf) | [OpenStax](https://openstax.org/details/books/anatomy-and-physiology) | CC BY 4.0 |
| Astronomy | retired | [Markdown](books/science/astronomy/book.md) | [text](books/science/astronomy/text.txt) | [PDF (161 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/astronomy.pdf) | [OpenStax](https://openstax.org/details/books/astronomy) | CC BY 4.0 |
| Biology | retired | [Markdown](books/science/biology/book.md) | [text](books/science/biology/text.txt) | [PDF (279 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/biology.pdf) | [OpenStax](https://openstax.org/details/books/biology) | CC BY 4.0 |
| Biology for AP® Courses | deprecated | [Markdown](books/science/biology-ap-courses/book.md) | [text](books/science/biology-ap-courses/text.txt) | [PDF (265 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/biology-ap-courses.pdf) | [OpenStax](https://openstax.org/details/books/biology-ap-courses) | CC BY-NC-SA 4.0 |
| Chemistry | retired | [Markdown](books/science/chemistry/book.md) | [text](books/science/chemistry/text.txt) | [PDF (218 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/chemistry.pdf) | [OpenStax](https://openstax.org/details/books/chemistry) | CC BY 4.0 |
| Chemistry: Atoms First | retired | [Markdown](books/science/chemistry-atoms-first/book.md) | [text](books/science/chemistry-atoms-first/text.txt) | [PDF (218 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/chemistry-atoms-first.pdf) | [OpenStax](https://openstax.org/details/books/chemistry-atoms-first) | CC BY 4.0 |
| College Physics | retired | [Markdown](books/science/college-physics/book.md) | [text](books/science/college-physics/text.txt) | [PDF (264 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/college-physics.pdf) | [OpenStax](https://openstax.org/details/books/college-physics) | CC BY 4.0 |
| The AP Physics Collection | retired | [Markdown](books/science/college-physics-ap-courses/book.md) | [text](books/science/college-physics-ap-courses/text.txt) | [PDF (106 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-science/college-physics-ap-courses.pdf) | [OpenStax](https://openstax.org/details/books/college-physics-ap-courses) | CC BY 4.0 |

## Computer Science

PDF release: [pdfs-computer-science](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-computer-science)

| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |
|---|---|---|---|---|---|---|
| Foundations of Information Systems | live | [Markdown](books/computer-science/foundations-information-systems/book.md) | [text](books/computer-science/foundations-information-systems/text.txt) | [PDF (26 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-computer-science/foundations-information-systems.pdf) | [OpenStax](https://openstax.org/details/books/foundations-information-systems) | CC BY-NC-SA 4.0 |
| Introduction to Computer Science | live | [Markdown](books/computer-science/introduction-computer-science/book.md) | [text](books/computer-science/introduction-computer-science/text.txt) | [PDF (56 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-computer-science/introduction-computer-science.pdf) | [OpenStax](https://openstax.org/details/books/introduction-computer-science) | CC BY-NC-SA 4.0 |
| Introduction to Python Programming | live | [Markdown](books/computer-science/introduction-python-programming/book.md) | [text](books/computer-science/introduction-python-programming/text.txt) | [PDF (10 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-computer-science/introduction-python-programming.pdf) | [OpenStax](https://openstax.org/details/books/introduction-python-programming) | CC BY-NC-SA 4.0 |
| Principles of Data Science | live | [Markdown](books/computer-science/principles-data-science/book.md) | [text](books/computer-science/principles-data-science/text.txt) | [PDF (37 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-computer-science/principles-data-science.pdf) | [OpenStax](https://openstax.org/details/books/principles-data-science) | CC BY-NC-SA 4.0 |

## Business

PDF release: [pdfs-business](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-business)

| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |
|---|---|---|---|---|---|---|
| Business Ethics | live | [Markdown](books/business/business-ethics/book.md) | [text](books/business/business-ethics/text.txt) | [PDF (51 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/business-ethics.pdf) | [OpenStax](https://openstax.org/details/books/business-ethics) | CC BY-NC-SA 4.0 |
| Business Law I Essentials 2e | live | [Markdown](books/business/business-law-i-essentials-2e/book.md) | [text](books/business/business-law-i-essentials-2e/text.txt) | [PDF (13 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/business-law-i-essentials-2e.pdf) | [OpenStax](https://openstax.org/details/books/business-law-i-essentials-2e) | CC BY-NC-SA 4.0 |
| Entrepreneurship | live | [Markdown](books/business/entrepreneurship/book.md) | [text](books/business/entrepreneurship/text.txt) | [PDF (129 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/entrepreneurship.pdf) | [OpenStax](https://openstax.org/details/books/entrepreneurship) | CC BY-NC-SA 4.0 |
| Introduction to Business 2e | live | [Markdown](books/business/introduction-business-2e/book.md) | [text](books/business/introduction-business-2e/text.txt) | [PDF (149 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/introduction-business-2e.pdf) | [OpenStax](https://openstax.org/details/books/introduction-business-2e) | CC BY-NC-SA 4.0 |
| Introduction to Intellectual Property | live | [Markdown](books/business/introduction-intellectual-property/book.md) | [text](books/business/introduction-intellectual-property/text.txt) | [PDF (25 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/introduction-intellectual-property.pdf) | [OpenStax](https://openstax.org/details/books/introduction-intellectual-property) | CC BY 4.0 |
| Introductory Business Statistics 2e | live | [Markdown](books/business/introductory-business-statistics-2e/book.md) | [text](books/business/introductory-business-statistics-2e/text.txt) | [PDF (23 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/introductory-business-statistics-2e.pdf) | [OpenStax](https://openstax.org/details/books/introductory-business-statistics-2e) | CC BY-NC-SA 4.0 |
| Organizational Behavior | live | [Markdown](books/business/organizational-behavior/book.md) | [text](books/business/organizational-behavior/text.txt) | [PDF (46 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/organizational-behavior.pdf) | [OpenStax](https://openstax.org/details/books/organizational-behavior) | CC BY-NC-SA 4.0 |
| Principles of Accounting, Volume 1: Financial Accounting | live | [Markdown](books/business/principles-financial-accounting/book.md) | [text](books/business/principles-financial-accounting/text.txt) | [PDF (167 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/principles-financial-accounting.pdf) | [OpenStax](https://openstax.org/details/books/principles-financial-accounting) | CC BY-NC-SA 4.0 |
| Principles of Accounting, Volume 2: Managerial Accounting | live | [Markdown](books/business/principles-managerial-accounting/book.md) | [text](books/business/principles-managerial-accounting/text.txt) | [PDF (90 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/principles-managerial-accounting.pdf) | [OpenStax](https://openstax.org/details/books/principles-managerial-accounting) | CC BY-NC-SA 4.0 |
| Principles of Finance 2e | live | [Markdown](books/business/principles-finance-2e/book.md) | [text](books/business/principles-finance-2e/text.txt) | [PDF (31 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/principles-finance-2e.pdf) | [OpenStax](https://openstax.org/details/books/principles-finance-2e) | CC BY-NC-SA 4.0 |
| Principles of Management | live | [Markdown](books/business/principles-management/book.md) | [text](books/business/principles-management/text.txt) | [PDF (66 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/principles-management.pdf) | [OpenStax](https://openstax.org/details/books/principles-management) | CC BY-NC-SA 4.0 |
| Principles of Marketing | live | [Markdown](books/business/principles-marketing/book.md) | [text](books/business/principles-marketing/text.txt) | [PDF (62 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/principles-marketing.pdf) | [OpenStax](https://openstax.org/details/books/principles-marketing) | CC BY-NC-SA 4.0 |
| Workplace Software and Skills | live | [Markdown](books/business/workplace-software-skills/book.md) | [text](books/business/workplace-software-skills/text.txt) | [PDF (290 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/workplace-software-skills.pdf) | [OpenStax](https://openstax.org/details/books/workplace-software-skills) | CC BY-NC-SA 4.0 |
| Business Law I Essentials | deprecated | [Markdown](books/business/business-law-i-essentials/book.md) | [text](books/business/business-law-i-essentials/text.txt) | [PDF (13 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/business-law-i-essentials.pdf) | [OpenStax](https://openstax.org/details/books/business-law-i-essentials) | CC BY-NC-SA 4.0 |
| Principles of Finance | deprecated | [Markdown](books/business/principles-finance/book.md) | [text](books/business/principles-finance/text.txt) | [PDF (32 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-business/principles-finance.pdf) | [OpenStax](https://openstax.org/details/books/principles-finance) | CC BY-NC-SA 4.0 |

## Social Sciences

PDF release: [pdfs-social-sciences](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-social-sciences)

| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |
|---|---|---|---|---|---|---|
| American Government 4e | live | [Markdown](books/social-sciences/american-government-4e/book.md) | [text](books/social-sciences/american-government-4e/text.txt) | [PDF (155 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/american-government-4e.pdf) | [OpenStax](https://openstax.org/details/books/american-government-4e) | CC BY-NC-SA 4.0 |
| Introduction to Anthropology | live | [Markdown](books/social-sciences/introduction-anthropology/book.md) | [text](books/social-sciences/introduction-anthropology/text.txt) | [PDF (101 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/introduction-anthropology.pdf) | [OpenStax](https://openstax.org/details/books/introduction-anthropology) | CC BY-NC-SA 4.0 |
| Introduction to Behavioral Neuroscience | live | [Markdown](books/social-sciences/introduction-behavioral-neuroscience/book.md) | [text](books/social-sciences/introduction-behavioral-neuroscience/text.txt) | [PDF (262 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/introduction-behavioral-neuroscience.pdf) | [OpenStax](https://openstax.org/details/books/introduction-behavioral-neuroscience) | CC BY-NC-SA 4.0 |
| Introduction to Political Science | live | [Markdown](books/social-sciences/introduction-political-science/book.md) | [text](books/social-sciences/introduction-political-science/text.txt) | [PDF (78 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/introduction-political-science.pdf) | [OpenStax](https://openstax.org/details/books/introduction-political-science) | CC BY-NC-SA 4.0 |
| Introduction to Sociology 3e | live | [Markdown](books/social-sciences/introduction-sociology-3e/book.md) | [text](books/social-sciences/introduction-sociology-3e/text.txt) | [PDF (48 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/introduction-sociology-3e.pdf) | [OpenStax](https://openstax.org/details/books/introduction-sociology-3e) | CC BY-NC-SA 4.0 |
| Lifespan Development | live | [Markdown](books/social-sciences/lifespan-development/book.md) | [text](books/social-sciences/lifespan-development/text.txt) | [PDF (75 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/lifespan-development.pdf) | [OpenStax](https://openstax.org/details/books/lifespan-development) | CC BY-NC-SA 4.0 |
| Principles of Economics 3e | live | [Markdown](books/social-sciences/principles-economics-3e/book.md) | [text](books/social-sciences/principles-economics-3e/text.txt) | [PDF (49 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-economics-3e.pdf) | [OpenStax](https://openstax.org/details/books/principles-economics-3e) | CC BY-NC-SA 4.0 |
| Principles of Macroeconomics 3e | live | [Markdown](books/social-sciences/principles-macroeconomics-3e/book.md) | [text](books/social-sciences/principles-macroeconomics-3e/text.txt) | [PDF (34 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-macroeconomics-3e.pdf) | [OpenStax](https://openstax.org/details/books/principles-macroeconomics-3e) | CC BY-NC-SA 4.0 |
| Principles of Microeconomics 3e | live | [Markdown](books/social-sciences/principles-microeconomics-3e/book.md) | [text](books/social-sciences/principles-microeconomics-3e/text.txt) | [PDF (29 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-microeconomics-3e.pdf) | [OpenStax](https://openstax.org/details/books/principles-microeconomics-3e) | CC BY-NC-SA 4.0 |
| Psychology 2e | live | [Markdown](books/social-sciences/psychology-2e/book.md) | [text](books/social-sciences/psychology-2e/text.txt) | [PDF (58 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/psychology-2e.pdf) | [OpenStax](https://openstax.org/details/books/psychology-2e) | CC BY-NC-SA 4.0 |
| American Government | retired | [Markdown](books/social-sciences/american-government/book.md) | [text](books/social-sciences/american-government/text.txt) | [PDF (153 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/american-government.pdf) | [OpenStax](https://openstax.org/details/books/american-government) | CC BY 4.0 |
| American Government 2e | retired | [Markdown](books/social-sciences/american-government-2e/book.md) | [text](books/social-sciences/american-government-2e/text.txt) | [PDF (151 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/american-government-2e.pdf) | [OpenStax](https://openstax.org/details/books/american-government-2e) | CC BY 4.0 |
| American Government 3e | retired | [Markdown](books/social-sciences/american-government-3e/book.md) | [text](books/social-sciences/american-government-3e/text.txt) | [PDF (156 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/american-government-3e.pdf) | [OpenStax](https://openstax.org/details/books/american-government-3e) | CC BY 4.0 |
| Introduction to Sociology 2e | retired | [Markdown](books/social-sciences/introduction-sociology-2e/book.md) | [text](books/social-sciences/introduction-sociology-2e/text.txt) | [PDF (39 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/introduction-sociology-2e.pdf) | [OpenStax](https://openstax.org/details/books/introduction-sociology-2e) | CC BY 4.0 |
| Principles of Economics | retired | [Markdown](books/social-sciences/principles-economics/book.md) | [text](books/social-sciences/principles-economics/text.txt) | [PDF (114 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-economics.pdf) | [OpenStax](https://openstax.org/details/books/principles-economics) | CC BY 4.0 |
| Principles of Economics 2e | retired | [Markdown](books/social-sciences/principles-economics-2e/book.md) | [text](books/social-sciences/principles-economics-2e/text.txt) | [PDF (52 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-economics-2e.pdf) | [OpenStax](https://openstax.org/details/books/principles-economics-2e) | CC BY 4.0 |
| Principles of Macroeconomics | retired | [Markdown](books/social-sciences/principles-macroeconomics/book.md) | [text](books/social-sciences/principles-macroeconomics/text.txt) | [PDF (83 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-macroeconomics.pdf) | [OpenStax](https://openstax.org/details/books/principles-macroeconomics) | CC BY 4.0 |
| Principles of Macroeconomics 2e | retired | [Markdown](books/social-sciences/principles-macroeconomics-2e/book.md) | [text](books/social-sciences/principles-macroeconomics-2e/text.txt) | [PDF (39 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-macroeconomics-2e.pdf) | [OpenStax](https://openstax.org/details/books/principles-macroeconomics-2e) | CC BY 4.0 |
| Principles of Macroeconomics for AP® Courses | retired | [Markdown](books/social-sciences/principles-macroeconomics-ap-courses/book.md) | [text](books/social-sciences/principles-macroeconomics-ap-courses/text.txt) | [PDF (12 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-macroeconomics-ap-courses.pdf) | [OpenStax](https://openstax.org/details/books/principles-macroeconomics-ap-courses) | CC BY 4.0 |
| Principles of Macroeconomics for AP® Courses 2e | retired | [Markdown](books/social-sciences/principles-macroeconomics-ap-courses-2e/book.md) | [text](books/social-sciences/principles-macroeconomics-ap-courses-2e/text.txt) | [PDF (33 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-macroeconomics-ap-courses-2e.pdf) | [OpenStax](https://openstax.org/details/books/principles-macroeconomics-ap-courses-2e) | CC BY 4.0 |
| Principles of Microeconomics | retired | [Markdown](books/social-sciences/principles-microeconomics/book.md) | [text](books/social-sciences/principles-microeconomics/text.txt) | [PDF (63 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-microeconomics.pdf) | [OpenStax](https://openstax.org/details/books/principles-microeconomics) | CC BY 4.0 |
| Principles of Microeconomics 2e | retired | [Markdown](books/social-sciences/principles-microeconomics-2e/book.md) | [text](books/social-sciences/principles-microeconomics-2e/text.txt) | [PDF (34 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-microeconomics-2e.pdf) | [OpenStax](https://openstax.org/details/books/principles-microeconomics-2e) | CC BY 4.0 |
| Principles of Microeconomics for AP® Courses | retired | [Markdown](books/social-sciences/principles-microeconomics-ap-courses/book.md) | [text](books/social-sciences/principles-microeconomics-ap-courses/text.txt) | [PDF (11 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-microeconomics-ap-courses.pdf) | [OpenStax](https://openstax.org/details/books/principles-microeconomics-ap-courses) | CC BY 4.0 |
| Principles of Microeconomics for AP® Courses 2e | retired | [Markdown](books/social-sciences/principles-microeconomics-ap-courses-2e/book.md) | [text](books/social-sciences/principles-microeconomics-ap-courses-2e/text.txt) | [PDF (31 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/principles-microeconomics-ap-courses-2e.pdf) | [OpenStax](https://openstax.org/details/books/principles-microeconomics-ap-courses-2e) | CC BY 4.0 |
| Psychology | retired | [Markdown](books/social-sciences/psychology/book.md) | [text](books/social-sciences/psychology/text.txt) | [PDF (66 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-social-sciences/psychology.pdf) | [OpenStax](https://openstax.org/details/books/psychology) | CC BY 4.0 |

## Humanities

PDF release: [pdfs-humanities](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-humanities)

| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |
|---|---|---|---|---|---|---|
| Introduction to Philosophy | live | [Markdown](books/humanities/introduction-philosophy/book.md) | [text](books/humanities/introduction-philosophy/text.txt) | [PDF (48 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-humanities/introduction-philosophy.pdf) | [OpenStax](https://openstax.org/details/books/introduction-philosophy) | CC BY-NC-SA 4.0 |
| U.S. History | live | [Markdown](books/humanities/us-history/book.md) | [text](books/humanities/us-history/text.txt) | [PDF (136 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-humanities/us-history.pdf) | [OpenStax](https://openstax.org/details/books/us-history) | CC BY-NC-SA 4.0 |
| World History, Volume 1: to 1500 | live | [Markdown](books/humanities/world-history-volume-1/book.md) | [text](books/humanities/world-history-volume-1/text.txt) | [PDF (201 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-humanities/world-history-volume-1.pdf) | [OpenStax](https://openstax.org/details/books/world-history-volume-1) | CC BY-NC-SA 4.0 |
| World History, Volume 2: from 1400 | live | [Markdown](books/humanities/world-history-volume-2/book.md) | [text](books/humanities/world-history-volume-2/text.txt) | [PDF (133 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-humanities/world-history-volume-2.pdf) | [OpenStax](https://openstax.org/details/books/world-history-volume-2) | CC BY-NC-SA 4.0 |
| Writing Guide with Handbook | live | [Markdown](books/humanities/writing-guide/book.md) | [text](books/humanities/writing-guide/text.txt) | [PDF (64 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-humanities/writing-guide.pdf) | [OpenStax](https://openstax.org/details/books/writing-guide) | CC BY-NC-SA 4.0 |

## Nursing

PDF release: [pdfs-nursing](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-nursing)

| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |
|---|---|---|---|---|---|---|
| Clinical Nursing Skills | live | [Markdown](books/nursing/clinical-nursing-skills/book.md) | [text](books/nursing/clinical-nursing-skills/text.txt) | [PDF (96 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-nursing/clinical-nursing-skills.pdf) | [OpenStax](https://openstax.org/details/books/clinical-nursing-skills) | CC BY-NC-SA 4.0 |
| Fundamentals of Nursing | live | [Markdown](books/nursing/fundamentals-nursing/book.md) | [text](books/nursing/fundamentals-nursing/text.txt) | [PDF (97 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-nursing/fundamentals-nursing.pdf) | [OpenStax](https://openstax.org/details/books/fundamentals-nursing) | CC BY-NC-SA 4.0 |
| Maternal-Newborn Nursing | live | [Markdown](books/nursing/maternal-newborn-nursing/book.md) | [text](books/nursing/maternal-newborn-nursing/text.txt) | [PDF (61 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-nursing/maternal-newborn-nursing.pdf) | [OpenStax](https://openstax.org/details/books/maternal-newborn-nursing) | CC BY-NC-SA 4.0 |
| Medical-Surgical Nursing | live | [Markdown](books/nursing/medical-surgical-nursing/book.md) | [text](books/nursing/medical-surgical-nursing/text.txt) | [PDF (73 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-nursing/medical-surgical-nursing.pdf) | [OpenStax](https://openstax.org/details/books/medical-surgical-nursing) | CC BY-NC-SA 4.0 |
| Nutrition for Nurses | live | [Markdown](books/nursing/nutrition/book.md) | [text](books/nursing/nutrition/text.txt) | [PDF (32 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-nursing/nutrition.pdf) | [OpenStax](https://openstax.org/details/books/nutrition) | CC BY-NC-SA 4.0 |
| Pharmacology for Nurses | live | [Markdown](books/nursing/pharmacology/book.md) | [text](books/nursing/pharmacology/text.txt) | [PDF (47 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-nursing/pharmacology.pdf) | [OpenStax](https://openstax.org/details/books/pharmacology) | CC BY-NC-SA 4.0 |
| Population Health for Nurses | live | [Markdown](books/nursing/population-health/book.md) | [text](books/nursing/population-health/text.txt) | [PDF (61 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-nursing/population-health.pdf) | [OpenStax](https://openstax.org/details/books/population-health) | CC BY-NC-SA 4.0 |
| Psychiatric-Mental Health Nursing | live | [Markdown](books/nursing/psychiatric-mental-health/book.md) | [text](books/nursing/psychiatric-mental-health/text.txt) | [PDF (29 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-nursing/psychiatric-mental-health.pdf) | [OpenStax](https://openstax.org/details/books/psychiatric-mental-health) | CC BY-NC-SA 4.0 |

## College Success

PDF release: [pdfs-college-success-cte](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-college-success-cte)

| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |
|---|---|---|---|---|---|---|
| College Success | live | [Markdown](books/college-success/college-success/book.md) | [text](books/college-success/college-success/text.txt) | [PDF (88 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-college-success-cte/college-success.pdf) | [OpenStax](https://openstax.org/details/books/college-success) | CC BY-NC-SA 4.0 |
| College Success Concise | live | [Markdown](books/college-success/college-success-concise/book.md) | [text](books/college-success/college-success-concise/text.txt) | [PDF (21 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-college-success-cte/college-success-concise.pdf) | [OpenStax](https://openstax.org/details/books/college-success-concise) | CC BY-NC-SA 4.0 |
| Preparing for College Success | live | [Markdown](books/college-success/preparing-for-college-success/book.md) | [text](books/college-success/preparing-for-college-success/text.txt) | [PDF (22 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-college-success-cte/preparing-for-college-success.pdf) | [OpenStax](https://openstax.org/details/books/preparing-for-college-success) | CC BY-NC-SA 4.0 |

## Spanish editions (Español)

PDF release: [pdfs-spanish-polish](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-spanish-polish)

| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |
|---|---|---|---|---|---|---|
| Cálculo volumen 1 | live | [Markdown](books/spanish/calculo-volumen-1/book.md) | [text](books/spanish/calculo-volumen-1/text.txt) | [PDF (43 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/calculo-volumen-1.pdf) | [OpenStax](https://openstax.org/details/books/cálculo-volumen-1) | CC BY-NC-SA 4.0 |
| Cálculo volumen 2 | live | [Markdown](books/spanish/calculo-volumen-2/book.md) | [text](books/spanish/calculo-volumen-2/text.txt) | [PDF (41 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/calculo-volumen-2.pdf) | [OpenStax](https://openstax.org/details/books/cálculo-volumen-2) | CC BY-NC-SA 4.0 |
| Cálculo volumen 3 | live | [Markdown](books/spanish/calculo-volumen-3/book.md) | [text](books/spanish/calculo-volumen-3/text.txt) | [PDF (67 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/calculo-volumen-3.pdf) | [OpenStax](https://openstax.org/details/books/cálculo-volumen-3) | CC BY-NC-SA 4.0 |
| Física universitaria volumen 1 | live | [Markdown](books/spanish/fisica-universitaria-volumen-1/book.md) | [text](books/spanish/fisica-universitaria-volumen-1/text.txt) | [PDF (72 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/fisica-universitaria-volumen-1.pdf) | [OpenStax](https://openstax.org/details/books/física-universitaria-volumen-1) | CC BY 4.0 |
| Física universitaria volumen 2 | live | [Markdown](books/spanish/fisica-universitaria-volumen-2/book.md) | [text](books/spanish/fisica-universitaria-volumen-2/text.txt) | [PDF (56 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/fisica-universitaria-volumen-2.pdf) | [OpenStax](https://openstax.org/details/books/física-universitaria-volumen-2) | CC BY 4.0 |
| Física universitaria volumen 3 | live | [Markdown](books/spanish/fisica-universitaria-volumen-3/book.md) | [text](books/spanish/fisica-universitaria-volumen-3/text.txt) | [PDF (49 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/fisica-universitaria-volumen-3.pdf) | [OpenStax](https://openstax.org/details/books/física-universitaria-volumen-3) | CC BY 4.0 |
| Introducción a la estadística | live | [Markdown](books/spanish/introduccion-estadistica/book.md) | [text](books/spanish/introduccion-estadistica/text.txt) | [PDF (25 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/introduccion-estadistica.pdf) | [OpenStax](https://openstax.org/details/books/introducción-estadística) | CC BY 4.0 |
| Introducción a la estadística empresarial | live | [Markdown](books/spanish/introduccion-estadistica-empresarial/book.md) | [text](books/spanish/introduccion-estadistica-empresarial/text.txt) | [PDF (23 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/introduccion-estadistica-empresarial.pdf) | [OpenStax](https://openstax.org/details/books/introducción-estadística-empresarial) | CC BY 4.0 |
| Precálculo 2ed | live | [Markdown](books/spanish/precalculo-2ed/book.md) | [text](books/spanish/precalculo-2ed/text.txt) | [PDF (104 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/precalculo-2ed.pdf) | [OpenStax](https://openstax.org/details/books/precálculo-2ed) | CC BY 4.0 |
| Química 2ed | live | [Markdown](books/spanish/quimica-2ed/book.md) | [text](books/spanish/quimica-2ed/text.txt) | [PDF (186 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/quimica-2ed.pdf) | [OpenStax](https://openstax.org/details/books/química-2ed) | CC BY 4.0 |
| Química: Comenzando con los átomos 2ed | live | [Markdown](books/spanish/quimica-comenzando-atomos-2ed/book.md) | [text](books/spanish/quimica-comenzando-atomos-2ed/text.txt) | [PDF (186 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/quimica-comenzando-atomos-2ed.pdf) | [OpenStax](https://openstax.org/details/books/química-comenzando-átomos-2ed) | CC BY 4.0 |

## Polish editions (Polski)

PDF release: [pdfs-spanish-polish](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-spanish-polish)

| Book | Edition status | Read (Markdown) | Plain text | PDF download | Official page | License |
|---|---|---|---|---|---|---|
| Fizyka dla szkół wyższych. Tom 1 | unlisted | [Markdown](books/polish/fizyka-dla-szko-wyzszych-tom-1/book.md) | [text](books/polish/fizyka-dla-szko-wyzszych-tom-1/text.txt) | [PDF (70 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/fizyka-dla-szko-wyzszych-tom-1.pdf) | [OpenStax](https://openstax.org/details/books/fizyka-dla-szkół-wyższych-tom-1) | CC BY-NC-SA 4.0 |
| Fizyka dla szkół wyższych. Tom 2 | unlisted | [Markdown](books/polish/fizyka-dla-szko-wyzszych-tom-2/book.md) | [text](books/polish/fizyka-dla-szko-wyzszych-tom-2/text.txt) | [PDF (57 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/fizyka-dla-szko-wyzszych-tom-2.pdf) | [OpenStax](https://openstax.org/details/books/fizyka-dla-szkół-wyższych-tom-2) | CC BY-NC-SA 4.0 |
| Fizyka dla szkół wyższych. Tom 3 | unlisted | [Markdown](books/polish/fizyka-dla-szko-wyzszych-tom-3/book.md) | [text](books/polish/fizyka-dla-szko-wyzszych-tom-3/text.txt) | [PDF (47 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/fizyka-dla-szko-wyzszych-tom-3.pdf) | [OpenStax](https://openstax.org/details/books/fizyka-dla-szkół-wyższych-tom-3) | CC BY-NC-SA 4.0 |
| Makroekonomia – Podstawy | unlisted | [Markdown](books/polish/makroekonomia-podstawy/book.md) | [text](books/polish/makroekonomia-podstawy/text.txt) | [PDF (11 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/makroekonomia-podstawy.pdf) | [OpenStax](https://openstax.org/details/books/makroekonomia-podstawy) | CC BY-NC-SA 4.0 |
| Marketing Podstawy | unlisted | — | — | — | [OpenStax](https://openstax.org/details/books/marketing-podstawy) | no free PDF |
| Mikroekonomia – Podstawy | unlisted | [Markdown](books/polish/mikroekonomia-podstawy/book.md) | [text](books/polish/mikroekonomia-podstawy/text.txt) | [PDF (8 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/mikroekonomia-podstawy.pdf) | [OpenStax](https://openstax.org/details/books/mikroekonomia-podstawy) | CC BY-NC-SA 4.0 |
| Psychologia | unlisted | [Markdown](books/polish/psychologia-polska/book.md) | [text](books/polish/psychologia-polska/text.txt) | [PDF (44 MB)](https://github.com/issdandavis/openstax-library/releases/download/pdfs-spanish-polish/psychologia-polska.pdf) | [OpenStax](https://openstax.org/details/books/psychologia-polska) | CC BY-NC-SA 4.0 |
| Zywienie | unlisted | — | — | — | [OpenStax](https://openstax.org/details/books/zywienie) | no free PDF |

## K12 / CTE pathways

Books tagged by OpenStax for K12 and Career & Technical Education ([openstax.org/k12/cte](https://openstax.org/k12/cte)).

### Career and Technical Education: Business

- [Business Ethics](books/business/business-ethics/book.md) (live)
- [Business Law I Essentials 2e](books/business/business-law-i-essentials-2e/book.md) (live)
- [Entrepreneurship](books/business/entrepreneurship/book.md) (live)
- [Introduction to Business 2e](books/business/introduction-business-2e/book.md) (live)
- [Principles of Accounting, Volume 1: Financial Accounting](books/business/principles-financial-accounting/book.md) (live)
- [Principles of Accounting, Volume 2: Managerial Accounting](books/business/principles-managerial-accounting/book.md) (live)
- [Principles of Finance 2e](books/business/principles-finance-2e/book.md) (live)
- [Principles of Management](books/business/principles-management/book.md) (live)
- [Principles of Marketing](books/business/principles-marketing/book.md) (live)
- [Workplace Software and Skills](books/business/workplace-software-skills/book.md) (live)

### Career and Technical Education: Career & Technical Education

- [American Government 4e](books/social-sciences/american-government-4e/book.md) (live)
- [Anatomy and Physiology 2e](books/science/anatomy-and-physiology-2e/book.md) (live)
- [Astronomy 2e](books/science/astronomy-2e/book.md) (live)
- [Biology 2e](books/science/biology-2e/book.md) (live)
- [Business Ethics](books/business/business-ethics/book.md) (live)
- [Business Law I Essentials 2e](books/business/business-law-i-essentials-2e/book.md) (live)
- [Chemistry 2e](books/science/chemistry-2e/book.md) (live)
- [College Algebra 2e](books/math/college-algebra-2e/book.md) (live)
- [Concepts of Biology](books/science/concepts-biology/book.md) (live)
- [Entrepreneurship](books/business/entrepreneurship/book.md) (live)
- [Introduction to Business 2e](books/business/introduction-business-2e/book.md) (live)
- [Introduction to Computer Science](books/computer-science/introduction-computer-science/book.md) (live)
- [Introduction to Political Science](books/social-sciences/introduction-political-science/book.md) (live)
- [Introduction to Sociology 3e](books/social-sciences/introduction-sociology-3e/book.md) (live)
- [Introductory Business Statistics 2e](books/business/introductory-business-statistics-2e/book.md) (live)
- [Introductory Statistics 2e](books/math/introductory-statistics-2e/book.md) (live)
- [Microbiology](books/science/microbiology/book.md) (live)
- [Organizational Behavior](books/business/organizational-behavior/book.md) (live)
- [Principles of Accounting, Volume 1: Financial Accounting](books/business/principles-financial-accounting/book.md) (live)
- [Principles of Accounting, Volume 2: Managerial Accounting](books/business/principles-managerial-accounting/book.md) (live)
- [Principles of Data Science](books/computer-science/principles-data-science/book.md) (live)
- [Principles of Economics 3e](books/social-sciences/principles-economics-3e/book.md) (live)
- [Principles of Finance 2e](books/business/principles-finance-2e/book.md) (live)
- [Principles of Macroeconomics 3e](books/social-sciences/principles-macroeconomics-3e/book.md) (live)
- [Principles of Management](books/business/principles-management/book.md) (live)
- [Principles of Marketing](books/business/principles-marketing/book.md) (live)
- [Principles of Microeconomics 3e](books/social-sciences/principles-microeconomics-3e/book.md) (live)
- [Psychology](books/social-sciences/psychology/book.md) (retired)
- [Psychology 2e](books/social-sciences/psychology-2e/book.md) (live)
- [U.S. History](books/humanities/us-history/book.md) (live)
- [University Physics Volume 1](books/science/university-physics-volume-1/book.md) (live)
- [University Physics Volume 2](books/science/university-physics-volume-2/book.md) (live)
- [University Physics Volume 3](books/science/university-physics-volume-3/book.md) (live)
- [Workplace Software and Skills](books/business/workplace-software-skills/book.md) (live)

### Career and Technical Education: Health Science

- [Anatomy and Physiology 2e](books/science/anatomy-and-physiology-2e/book.md) (live)
- [Clinical Nursing Skills](books/nursing/clinical-nursing-skills/book.md) (live)
- [Fundamentals of Nursing](books/nursing/fundamentals-nursing/book.md) (live)
- [Lifespan Development](books/social-sciences/lifespan-development/book.md) (live)
- [Maternal-Newborn Nursing](books/nursing/maternal-newborn-nursing/book.md) (live)
- [Medical-Surgical Nursing](books/nursing/medical-surgical-nursing/book.md) (live)
- [Nutrition for Nurses](books/nursing/nutrition/book.md) (live)
- [Pharmacology for Nurses](books/nursing/pharmacology/book.md) (live)
- [Population Health for Nurses](books/nursing/population-health/book.md) (live)
- [Psychiatric-Mental Health Nursing](books/nursing/psychiatric-mental-health/book.md) (live)

### Career and Technical Education: Information Technology

- [Introduction to Computer Science](books/computer-science/introduction-computer-science/book.md) (live)
- [Introduction to Python Programming](books/computer-science/introduction-python-programming/book.md) (live)
- [Principles of Data Science](books/computer-science/principles-data-science/book.md) (live)
- [Workplace Software and Skills](books/business/workplace-software-skills/book.md) (live)

### College Readiness: College Success

- [College Success](books/college-success/college-success/book.md) (live)
- [Preparing for College Success](books/college-success/preparing-for-college-success/book.md) (live)
- [Principles of Macroeconomics for AP® Courses 2e](books/social-sciences/principles-macroeconomics-ap-courses-2e/book.md) (retired)
- [Principles of Microeconomics for AP® Courses 2e](books/social-sciences/principles-microeconomics-ap-courses-2e/book.md) (retired)
- [The AP Physics Collection](books/science/college-physics-ap-courses/book.md) (retired)
- [Writing Guide with Handbook](books/humanities/writing-guide/book.md) (live)

### Math: Algebra

- [Algebra 1](books/math/algebra-1/book.md) (live)
- [Algebra and Trigonometry 2e](books/math/algebra-and-trigonometry-2e/book.md) (live)
- [College Algebra 2e](books/math/college-algebra-2e/book.md) (live)
- [College Algebra 2e with Corequisite Support](books/math/college-algebra-corequisite-support-2e/book.md) (live)
- [Elementary Algebra 2e](books/math/elementary-algebra-2e/book.md) (live)
- [Intermediate Algebra 2e](books/math/intermediate-algebra-2e/book.md) (live)
- [Prealgebra 2e](books/math/prealgebra-2e/book.md) (live)

### Math: Calculus

- [Calculus Volume 1](books/math/calculus-volume-1/book.md) (live)
- [Calculus Volume 2](books/math/calculus-volume-2/book.md) (live)
- [Calculus Volume 3](books/math/calculus-volume-3/book.md) (live)

### Math: Math

- [Algebra 1](books/math/algebra-1/book.md) (live)
- [Calculus Volume 1](books/math/calculus-volume-1/book.md) (live)
- [Calculus Volume 2](books/math/calculus-volume-2/book.md) (live)
- [Calculus Volume 3](books/math/calculus-volume-3/book.md) (live)
- [College Algebra 2e](books/math/college-algebra-2e/book.md) (live)
- [College Algebra 2e with Corequisite Support](books/math/college-algebra-corequisite-support-2e/book.md) (live)
- [Elementary Algebra 2e](books/math/elementary-algebra-2e/book.md) (live)
- [Intermediate Algebra 2e](books/math/intermediate-algebra-2e/book.md) (live)
- [Introductory Statistics 2e](books/math/introductory-statistics-2e/book.md) (live)
- [Prealgebra 2e](books/math/prealgebra-2e/book.md) (live)
- [Precalculus 2e](books/math/precalculus-2e/book.md) (live)
- [Statistics](books/math/statistics/book.md) (live)

### Math: Precalculus

- [Precalculus 2e](books/math/precalculus-2e/book.md) (live)

### Math: Statistics

- [Statistics](books/math/statistics/book.md) (live)

### Science: Anatomy & Physiology

- [Anatomy and Physiology 2e](books/science/anatomy-and-physiology-2e/book.md) (live)

### Science: Astronomy

- [Astronomy 2e](books/science/astronomy-2e/book.md) (live)

### Science: Biology

- [Anatomy and Physiology 2e](books/science/anatomy-and-physiology-2e/book.md) (live)
- [Biology 2e](books/science/biology-2e/book.md) (live)
- [Biology for AP® Courses](books/science/biology-ap-courses/book.md) (deprecated)
- [Biology for AP® Courses 2e](books/science/biology-ap-courses-2e/book.md) (live)
- [Concepts of Biology](books/science/concepts-biology/book.md) (live)
- [Microbiology](books/science/microbiology/book.md) (live)

### Science: Chemistry

- [Chemistry 2e](books/science/chemistry-2e/book.md) (live)
- [Chemistry: Atoms First 2e](books/science/chemistry-atoms-first-2e/book.md) (live)

### Science: Physics

- [College Physics 2e](books/science/college-physics-2e/book.md) (live)
- [College Physics For AP® Courses 2e](books/science/college-physics-ap-courses-2e/book.md) (live)
- [Physics](books/science/physics/book.md) (live)
- [The AP Physics Collection](books/science/college-physics-ap-courses/book.md) (retired)
- [University Physics Volume 1](books/science/university-physics-volume-1/book.md) (live)
- [University Physics Volume 2](books/science/university-physics-volume-2/book.md) (live)
- [University Physics Volume 3](books/science/university-physics-volume-3/book.md) (live)

### Science: Science

- [Anatomy and Physiology 2e](books/science/anatomy-and-physiology-2e/book.md) (live)
- [Astronomy 2e](books/science/astronomy-2e/book.md) (live)
- [Biology 2e](books/science/biology-2e/book.md) (live)
- [Biology for AP® Courses](books/science/biology-ap-courses/book.md) (deprecated)
- [Biology for AP® Courses 2e](books/science/biology-ap-courses-2e/book.md) (live)
- [Chemistry 2e](books/science/chemistry-2e/book.md) (live)
- [Chemistry: Atoms First 2e](books/science/chemistry-atoms-first-2e/book.md) (live)
- [College Physics 2e](books/science/college-physics-2e/book.md) (live)
- [College Physics For AP® Courses 2e](books/science/college-physics-ap-courses-2e/book.md) (live)
- [Concepts of Biology](books/science/concepts-biology/book.md) (live)
- [Microbiology](books/science/microbiology/book.md) (live)
- [Physics](books/science/physics/book.md) (live)
- [University Physics Volume 1](books/science/university-physics-volume-1/book.md) (live)
- [University Physics Volume 2](books/science/university-physics-volume-2/book.md) (live)
- [University Physics Volume 3](books/science/university-physics-volume-3/book.md) (live)

### Social Studies: American Government

- [American Government 4e](books/social-sciences/american-government-4e/book.md) (live)

### Social Studies: Economics

- [Principles of Economics 3e](books/social-sciences/principles-economics-3e/book.md) (live)
- [Principles of Macroeconomics 3e](books/social-sciences/principles-macroeconomics-3e/book.md) (live)
- [Principles of Macroeconomics for AP® Courses 2e](books/social-sciences/principles-macroeconomics-ap-courses-2e/book.md) (retired)
- [Principles of Microeconomics 3e](books/social-sciences/principles-microeconomics-3e/book.md) (live)
- [Principles of Microeconomics for AP® Courses 2e](books/social-sciences/principles-microeconomics-ap-courses-2e/book.md) (retired)

### Social Studies: Psychology

- [Psychology 2e](books/social-sciences/psychology-2e/book.md) (live)

### Social Studies: Social Studies

- [American Government 4e](books/social-sciences/american-government-4e/book.md) (live)
- [Introduction to Sociology 3e](books/social-sciences/introduction-sociology-3e/book.md) (live)
- [Principles of Economics 3e](books/social-sciences/principles-economics-3e/book.md) (live)
- [Principles of Macroeconomics 3e](books/social-sciences/principles-macroeconomics-3e/book.md) (live)
- [Principles of Microeconomics 3e](books/social-sciences/principles-microeconomics-3e/book.md) (live)
- [Psychology](books/social-sciences/psychology/book.md) (retired)
- [Psychology 2e](books/social-sciences/psychology-2e/book.md) (live)
- [U.S. History](books/humanities/us-history/book.md) (live)
- [World History, Volume 1: to 1500](books/humanities/world-history-volume-1/book.md) (live)
- [World History, Volume 2: from 1400](books/humanities/world-history-volume-2/book.md) (live)

### Social Studies: Sociology

- [Introduction to Sociology 3e](books/social-sciences/introduction-sociology-3e/book.md) (live)

### Social Studies: U.S. History

- [U.S. History](books/humanities/us-history/book.md) (live)

### Social Studies: World History

- [World History, Volume 1: to 1500](books/humanities/world-history-volume-1/book.md) (live)
- [World History, Volume 2: from 1400](books/humanities/world-history-volume-2/book.md) (live)

## Not included

- College Physics with Courseware (retired): No free PDF download offered by OpenStax (no pdf_url in OpenStax CMS).
- Introduction to Business (deprecated): No free PDF download offered by OpenStax (no pdf_url in OpenStax CMS).
- Introduction to Sociology (retired): No free PDF download offered by OpenStax (no pdf_url in OpenStax CMS).
- Life, Liberty, and the Pursuit of Happiness (retired): No free PDF download offered by OpenStax (no pdf_url in OpenStax CMS).
- Marketing Podstawy (unlisted, Polish): No free PDF download offered by OpenStax (no pdf_url in OpenStax CMS).
- Zywienie (unlisted, Polish): No free PDF download offered by OpenStax (no pdf_url in OpenStax CMS).

## PDF releases

- [pdfs-business](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-business): 15 PDFs, 1.19 GB
- [pdfs-college-success-cte](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-college-success-cte): 3 PDFs, 0.13 GB
- [pdfs-computer-science](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-computer-science): 4 PDFs, 0.13 GB
- [pdfs-humanities](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-humanities): 5 PDFs, 0.58 GB
- [pdfs-math](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-math): 23 PDFs, 1.60 GB
- [pdfs-nursing](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-nursing): 8 PDFs, 0.49 GB
- [pdfs-science](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-science): 24 PDFs, 4.94 GB
- [pdfs-social-sciences](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-social-sciences): 25 PDFs, 1.93 GB
- [pdfs-spanish-polish](https://github.com/issdandavis/openstax-library/releases/tag/pdfs-spanish-polish): 17 PDFs, 1.09 GB

## License & attribution

See [ATTRIBUTION.md](ATTRIBUTION.md). Most current OpenStax editions are **CC BY-NC-SA 4.0** (noncommercial, share-alike); many older/retired editions and some others are **CC BY 4.0**. The `license` field for each book is authoritative. Access for free at https://openstax.org.
