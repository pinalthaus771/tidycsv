# tidycsv

Finds CSV rows with the wrong number of columns. Early version: it reports problems but does not fix them yet.

## Use

    python tidycsv.py data.csv
    python tidycsv.py data.tsv -d $'\t'

Exit code: 0 clean, 1 bad rows found, 2 file could not be read.

## Test

    python -m unittest
