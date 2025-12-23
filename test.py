import requests
from bs4 import BeautifulSoup
import math
import time

url = "https://www.serioussport.co.uk/cricket/cricket-bats"

headers = {
    "accept": "*/*",
    "accept-language": "en-US,en;q=0.5",
    "priority": "u=1, i",
    "sec-ch-ua": "\"Brave\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "sec-gpc": "1",
    "x-requested-with": "XMLHttpRequest",
    "referrer": "https://www.serioussport.co.uk/cricket/cricket-bats"
}

# Values from the user's snippet
request_verification_token = "CfDJ8GEumymXwB5Ku7ZN54QR7xUMsLgTJ6kdAE9gBKNTsh5ZfzxYLtCZQUppL4k3OK7RUIrEjTYEki4e5gOPoUv0A_wtNK2r9qnj2ZLiXTkPGuR-a6WKo-_a77XCe8HeCna85iD-OlRxWo2mMfZQxbPjTvM"

def get_page(page_num=1, is_page_load=False):
    payload = {
        '__RequestVerificationToken': (None, request_verification_token),
        'SettingsForm.PreSavedSearchId': (None, '29'),
    }
    
    if is_page_load:
        payload['isPageLoad'] = (None, 'true')
    else:
        payload['isPaging'] = (None, 'true')
        payload['page'] = (None, str(page_num))
        # Add filters if needed, matching the second request example broadly
        # payload['minPrice'] = (None, '4')
        # payload['maxPrice'] = (None, '880')
        # payload['SortBy'] = (None, 'CheapestPrice:Descending')
        # payload['ResultsPerPage'] = (None, '27')

    # Using files parameter to force multipart/form-data
    # requests will generate the boundary automatically
    response = requests.post(url, headers=headers, files=payload)
    return response

# 1. Get First Page
print(f"Fetching Page 1...")
response_1 = get_page(page_num=1, is_page_load=True)

if response_1.status_code != 200:
    print(f"Failed to fetch page 1: {response_1.status_code}")
    exit()

soup = BeautifulSoup(response_1.text, 'html.parser')

# 2. Extract Total Products
# Looking for: <span data-total-number>422</span>
total_span = soup.find('span', attrs={'data-total-number': True})

if total_span:
    total_products = int(total_span.text.strip())
    print(f"Total products found: {total_products}")
else:
    print("Could not find total product count. Defaulting to 1 page or exiting.")
    # Fallback or exit
    total_products = 0

# 3. Calculate Pages
PER_PAGE = 27 # Based on "You've viewed 27..."
total_pages = math.ceil(total_products / PER_PAGE)
print(f"Total pages to fetch: {total_pages}")

# 4. Loop for remaining pages
for page in range(2, total_pages + 1):
    print(f"Fetching Page {page}...")
    resp = get_page(page_num=page, is_page_load=False)
    
    if resp.status_code == 200:
        # Process the response here
        # For now, just printing the length of content as a sanity check
        print(f"Page {page} fetched. Content length: {len(resp.text[:100])}")
        # save html in requests dir 
        open(f"requests_dir/page_{page}.html", "w", encoding="utf-8").write(resp.text)
    else:
        print(f"Failed to fetch page {page}: {resp.status_code}")
    
    # Be nice to the server
    time.sleep(1)

print("Done.")
