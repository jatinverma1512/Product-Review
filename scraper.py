# Functions for scraping product reviews 

import requests
from bs4 import BeautifulSoup


def scrape_amazon_reviews(url, max_reviews=20):
    """
    Scrape reviews from an Amazon product page (first page only, with timeout).
    Returns a list of review texts (up to max_reviews), or an error/debug message.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "DNT": "1",
        "Connection": "keep-alive",
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
    except requests.exceptions.Timeout:
        return ["Request timed out. Amazon may be blocking or is too slow."]
    except Exception as e:
        return [f"Request failed: {e}"]
    if response.status_code != 200:
        return [f"Failed to fetch page. Status code: {response.status_code}"]
    soup = BeautifulSoup(response.text, 'html.parser')
    review_divs = soup.find_all('span', {'data-hook': 'review-body'})
    if not review_divs:
        review_divs = soup.find_all('span', {'data-hook': 'review-text-content'})
    if not review_divs:
        snippet = soup.prettify()[:1000]
        return [f"No reviews found. HTML snippet:\n{snippet}"]
    reviews = []
    for div in review_divs:
        text = div.get_text(strip=True)
        if text:
            reviews.append(text)
        if len(reviews) >= max_reviews:
            break
    return reviews[:max_reviews]


def scrape_flipkart_reviews(url, max_reviews=20):
    """
    Scrape reviews from a Flipkart product page (first page only, with timeout).
    Returns a list of review texts (up to max_reviews), or an error/debug message.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "DNT": "1",
        "Connection": "keep-alive",
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
    except requests.exceptions.Timeout:
        return ["Request timed out. Flipkart may be blocking or is too slow."]
    except Exception as e:
        return [f"Request failed: {e}"]
    if response.status_code != 200:
        return [f"Failed to fetch page. Status code: {response.status_code}"]
    soup = BeautifulSoup(response.text, 'html.parser')
    # Flipkart review texts are often in divs with class '_6K-7Co' or '_16PBlm'
    review_divs = soup.find_all('div', {'class': '_6K-7Co'})
    if not review_divs:
        review_divs = soup.find_all('div', {'class': '_16PBlm'})
    if not review_divs:
        snippet = soup.prettify()[:1000]
        return [f"No reviews found. HTML snippet:\n{snippet}"]
    reviews = []
    for div in review_divs:
        text = div.get_text(strip=True)
        if text:
            reviews.append(text)
        if len(reviews) >= max_reviews:
            break
    return reviews[:max_reviews] 