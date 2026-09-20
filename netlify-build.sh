#!/usr/bin/env bash
# Assembles exactly what the site needs into dist/ for Netlify to publish.
# Anything not copied here (README, the zip, the single-file copy) stays private.
set -euo pipefail

rm -rf dist
mkdir -p dist
cp index.html dist/
cp -r assets dist/assets

# Netlify exposes the site address as $URL during a build. Social networks need an
# absolute image URL, and search engines want a canonical link, so fill both in.
SITE="${URL:-}"
if [ -n "$SITE" ]; then
  SITE="${SITE%/}"
  sed -i "s|content=\"assets/social-share.jpg\"|content=\"$SITE/assets/social-share.jpg\"|" dist/index.html
  sed -i "s|</head>|<link rel=\"canonical\" href=\"$SITE/\">\n</head>|" dist/index.html
  echo "Absolute URLs set to $SITE"
else
  echo "No \$URL in the environment — leaving the social image as a relative path."
fi

echo "Published files:"
find dist -type f | sort
