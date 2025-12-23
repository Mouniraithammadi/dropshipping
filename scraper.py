from playwright.sync_api import sync_playwright
import time
from bs4 import BeautifulSoup
import json
# Existing logic to read categories

with open("cats.txt", "r") as f:
    categorys = [line.strip() for line in f.readlines() if line.strip()]

if categorys:
    test = categorys[0]
    print(f"First category: {test}")





def get_count(html):
    soup = BeautifulSoup(html, 'html.parser')

    # 2. Extract Total Products
    # Looking for: <span data-total-number>422</span>
    total_span = soup.find('span', attrs={'data-total-number': True})

    if total_span:
        return int(total_span.text.strip())
        
    else:
        return 0

def extract_urls(html):
    soup = BeautifulSoup(html, 'html.parser')
    selector = ".teaser-product a.teaser-product__link-overlay"
    links = soup.select(selector)
    return [link.get("href") for link in links]
def scrap_category_products_urls(urls:list   ):
    results = {}
    urls = urls[:1]
    def on_response(response):
        
        if response.url in categorys:
            open("ex.html", "w").write(response.text())
            results[response.url]['links'] += extract_urls(response.text())
            if results[response.url]['count'] == 0:
                results[response.url]['count'] = get_count(response.text())
            
    with sync_playwright() as p:
        # Launch Firefox
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        page.on("response", on_response)

        for url in urls:
            results[url] = {'links': [], 'count': 0}
            
            # Navigate to a starting page (e.g., Google or blank)
            page.goto(url)
            page.wait_for_selector("#ProductsSearchForm > div.results__content > div.load-more > button")
            # results[url]['count'] > len(results[url]['links'])
            while page.is_visible("#ProductsSearchForm > div.results__content > div.load-more > button" , timeout=5000) :
                try:
                    page.click("#ProductsSearchForm > div.results__content > div.load-more > button")
                    print("scraping next page")
                    print(len(results))
                except Exception as e:
                       
                    break
        # save to json 
        json.dump(results , open("results.json" , "w" , encoding="utf-8") )
        
        browser.close()




def scrap_product(url:str):
    with sync_playwright() as p:
        # Launch Firefox
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        page.goto(url)
        
    
if __name__ == "__main__":
    scrap_category_products_urls(categorys)