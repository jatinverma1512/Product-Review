from flask import Flask, render_template, request
from scraper import scrape_amazon_reviews, scrape_flipkart_reviews
from nlp_utils import clean_text, analyze_sentiment

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    results = None
    reviews = []
    site = None
    if request.method == 'POST':
        url = request.form.get('url')
        if 'amazon.' in url:
            site = 'Amazon'
            raw_reviews = scrape_amazon_reviews(url)
        elif 'flipkart.' in url:
            site = 'Flipkart'
            raw_reviews = scrape_flipkart_reviews(url)
        else:
            raw_reviews = ["Please enter a valid Amazon or Flipkart product URL."]
        if raw_reviews and isinstance(raw_reviews, list):
            for review in raw_reviews:
                cleaned = clean_text(review)
                sentiment = analyze_sentiment(cleaned)
                reviews.append({'text': review, 'sentiment': sentiment})
            results = f"Found {len(reviews)} reviews from {site}." if site else "No valid site detected."
        else:
            results = "No reviews found or failed to scrape."
    return render_template('index.html', results=results, reviews=reviews)

if __name__ == '__main__':
    app.run(debug=True) 