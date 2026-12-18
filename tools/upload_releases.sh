#!/bin/bash
cd /workspace/openstax-library
for tag in pdfs-math pdfs-science pdfs-computer-science pdfs-business pdfs-social-sciences pdfs-humanities pdfs-nursing pdfs-college-success-cte pdfs-spanish-polish; do
  n=$(ls release_stage/$tag | wc -l)
  if ! gh release view $tag >/dev/null 2>&1; then
    gh release create $tag --target main --title "OpenStax PDFs: ${tag#pdfs-}" --notes "Official OpenStax PDF downloads for ${n} books (${tag}). Text, Markdown and catalog.json are in the repository. Access for free at https://openstax.org. See ATTRIBUTION.md for per-book licenses." || { echo "CREATE_FAIL $tag"; continue; }
  fi
  for f in release_stage/$tag/*.pdf; do
    ok=0
    for try in 1 2 3; do gh release upload $tag "$f" --clobber && { ok=1; break; }; sleep 10; done
    [ $ok = 1 ] && echo "UPLOADED $tag $(basename $f)" || echo "UPLOAD_FAIL $tag $(basename $f)"
  done
  echo "DONE $tag"
done
echo ALL_DONE
