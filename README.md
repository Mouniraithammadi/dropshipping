# Product Link Collection

A Python scraper that reads category URLs from `cats.txt` and records product links and listing counts in `results.json`. The main entry point collects links. The separate `scrap_product` function only opens an individual page.

## Try one category

1. Review [requirments.txt](requirments.txt) and install Playwright and Beautiful Soup in a virtual environment.
2. Install Firefox with `python -m playwright install firefox`. The script opens a visible browser window.
3. Back up `results.json` and put one permitted category URL per line in a test copy of `cats.txt`.
4. Run `python scraper.py` from the directory containing those files.

The output is keyed by category URL. Each entry contains `count` and `links`. Compare the reported count with the number of distinct links. If they differ, check the load-more selector and inspect the saved [example HTML](ex.html) before retrying.
