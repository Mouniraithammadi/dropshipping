# Product Link Collection

A Python scraper that reads category URLs from `cats.txt` and records product links and listing counts in `results.json`. The main entry point collects links. The separate `scrap_product` function only opens an individual page.

## Try one category

1. Review [requirments.txt](requirments.txt) and install Playwright and Beautiful Soup in a virtual environment.
2. Install Firefox with `python -m playwright install firefox`. The script opens a visible browser window.
3. Back up `results.json` and put one permitted category URL per line in a test copy of `cats.txt`.
4. Run `python scraper.py` from the directory containing those files.

The output is keyed by category URL. Each entry contains `count` and `links`. Compare the reported count with the number of distinct links. If they differ, check the load-more selector and inspect the saved [example HTML](ex.html) before retrying.

## Read a category result

A small illustrative entry in `results.json` looks like this.

```json
{
  "https://example.org/category": {
    "count": 3,
    "links": ["/item/a", "/item/b", "/item/b"]
  }
}
```

The raw list has three entries but only two unique products. Compare the distinct URLs with `count` before treating the category as complete. In [scraper.py](scraper.py), `get_count` reads the advertised total and `extract_urls` reads the links from each response.

---

**Topics** · [python](https://github.com/topics/python) · [playwright](https://github.com/topics/playwright) · [beautifulsoup](https://github.com/topics/beautifulsoup) · [ecommerce](https://github.com/topics/ecommerce) · [json](https://github.com/topics/json) · [web-scraping](https://github.com/topics/web-scraping)
