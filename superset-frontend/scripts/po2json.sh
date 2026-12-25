#!/bin/bash


# This script generates .json files from .po translation files
# these json files are used by the frontend to load translations

set -e

export NODE_NO_WARNINGS=1

for file in $( find ../superset/translations/** -name '*.po' );
do
  extension=${file##*.}
  filename="${file%.*}"
  if [ $extension == "po" ]
  then
    echo "po2json-cli.js --domain superset $file $filename.json"
    node scripts/po2json-cli.js --domain superset "$file" "$filename.json"
    # messages.json is gitignored (generated output); oxfmt >=0.62 respects
    # .gitignore even for explicitly-passed paths, so it would otherwise
    # exit non-zero here with "All matched files may have been excluded by
    # ignore rules." Skip the format step for this file instead of failing.
    oxfmt --write --no-error-on-unmatched-pattern "$(realpath "$filename.json")"
  fi
done
