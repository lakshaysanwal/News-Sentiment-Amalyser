'''

# 🔧 Modified backend for smart trend prediction

from flask import Flask, render_template
import requests
from bs4 import BeautifulSoup
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from collections import Counter, defaultdict
import re
import plotly.graph_objs as go

nltk.download('vader_lexicon')
nltk.download('stopwords')

app = Flask(__name__)
sia = SentimentIntensityAnalyzer()

# Function to fetch headlines from RSS Feed
def fetch_headlines():
    url = 'https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en'
    r = requests.get(url)
    soup = BeautifulSoup(r.content, features="xml")
    headlines = [item.title.text for item in soup.findAll('item')]
    return headlines

# Preprocess and clean text
def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]', '', text)
    return text

# Assign sentiment label
def get_sentiment(text):
    score = sia.polarity_scores(text)
    if score['compound'] >= 0.05:
        return 'Positive'
    elif score['compound'] <= -0.05:
        return 'Negative'
    else:
        return 'Neutral'

@app.route('/')
def index():
    headlines = fetch_headlines()
    sentiment_counts = {'Positive': 0, 'Negative': 0, 'Neutral': 0}
    keyword_sentiment_map = defaultdict(lambda: {'Positive': 0, 'Negative': 0, 'Neutral': 0})
    headline_sentiments = []

    stopwords = set(nltk.corpus.stopwords.words('english'))

    for h in headlines:
        clean_text = preprocess(h)
        sentiment = get_sentiment(clean_text)
        sentiment_counts[sentiment] += 1
        headline_sentiments.append({'headline': h, 'sentiment': sentiment})

        for word in clean_text.split():
            if word not in stopwords:
                keyword_sentiment_map[word][sentiment] += 1

    # Aggregate top 5 keywords by total count
    keyword_scores = {
        word: sum(sentiments.values())
        for word, sentiments in keyword_sentiment_map.items()
    }
    top_keywords = sorted(keyword_scores.items(), key=lambda x: x[1], reverse=True)[:5]

    # For each top keyword, find dominant sentiment
    trending_keywords = [
        {
            'word': word,
            'sentiment': max(keyword_sentiment_map[word], key=keyword_sentiment_map[word].get)
        }
        for word, _ in top_keywords
    ]

    # Improved pie chart styling
    labels = list(sentiment_counts.keys())
    values = list(sentiment_counts.values())
    pie_chart = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.4,
        marker=dict(colors=['#00ff88', '#ffc107', '#ff4c4c'], line=dict(color='#121212', width=2)),
        hoverinfo='label+percent',
        textinfo='value'
    )])
    pie_chart.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Times New Roman', color='white'),
        title=dict(text='Sentiment Distribution', font=dict(size=24), x=0.5)
    )
    pie_div = pie_chart.to_html(full_html=False)

    return render_template('index.html',
                           headline_sentiments=headline_sentiments,
                           sentiment_counts=sentiment_counts,
                           pie_div=pie_div,
                           trending_keywords=trending_keywords)

if __name__ == '__main__':
    app.run(debug=True)
'''
# 🔧 Modified backend for smart trend prediction + line graph simulation

from flask import Flask, render_template
import requests
from bs4 import BeautifulSoup
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from collections import Counter, defaultdict
import re
import plotly.graph_objs as go
import random

nltk.download('vader_lexicon')
nltk.download('stopwords')

app = Flask(__name__)
sia = SentimentIntensityAnalyzer()

# Function to fetch headlines from RSS Feed
def fetch_headlines():
    url = 'https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en'
    r = requests.get(url)
    soup = BeautifulSoup(r.content, features="xml")
    headlines = [item.title.text for item in soup.findAll('item')]
    return headlines

# Preprocess and clean text
def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]', '', text)
    return text

# Assign sentiment label
def get_sentiment(text):
    score = sia.polarity_scores(text)
    if score['compound'] >= 0.05:
        return 'Positive'
    elif score['compound'] <= -0.05:
        return 'Negative'
    else:
        return 'Neutral'

@app.route('/')
def index():
    headlines = fetch_headlines()
    sentiment_counts = {'Positive': 0, 'Negative': 0, 'Neutral': 0}
    keyword_sentiment_map = defaultdict(lambda: {'Positive': 0, 'Negative': 0, 'Neutral': 0})
    headline_sentiments = []

    stopwords = set(nltk.corpus.stopwords.words('english'))

    for h in headlines:
        clean_text = preprocess(h)
        sentiment = get_sentiment(clean_text)
        sentiment_counts[sentiment] += 1
        headline_sentiments.append({'headline': h, 'sentiment': sentiment})

        for word in clean_text.split():
            if word not in stopwords:
                keyword_sentiment_map[word][sentiment] += 1

    # Aggregate top 5 keywords by total count
    keyword_scores = {
        word: sum(sentiments.values())
        for word, sentiments in keyword_sentiment_map.items()
    }
    top_keywords = sorted(keyword_scores.items(), key=lambda x: x[1], reverse=True)[:5]

    # For each top keyword, find dominant sentiment
    trending_keywords = [
        {
            'word': word,
            'sentiment': max(keyword_sentiment_map[word], key=keyword_sentiment_map[word].get)
        }
        for word, _ in top_keywords
    ]

    # 📊 Line Chart Data Simulation (Next step will convert this to real-time)
    timeline = [f"Day {i}" for i in range(1, 8)]  # Simulating a 7-day timeline
    line_trends = []
    for kw in trending_keywords:
        line_trends.append({
            'keyword': kw['word'],
            'counts': [random.randint(3, 20) for _ in range(7)]  # Random frequency per day
        })

    # 🍩 Pie Chart
    # Pie Chart
    labels = list(sentiment_counts.keys())
    values = list(sentiment_counts.values())

    # Define sentiment-color mapping
    sentiment_color_map = {
        'Positive': '#00c853',
        'Neutral': '#eee600',
        'Negative': '#c32148'
    }

    # Apply correct colors based on labels
    colors = [sentiment_color_map.get(label, '#888888') for label in labels]

    pie_chart = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.4,
        marker=dict(colors=colors, line=dict(color='#121212', width=2)),
        hoverinfo='label+percent',
        textinfo='value'
    )])

    pie_chart.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Times New Roman', color='White '),
        title=dict(text='Sentiment Snapshot(with their values)', font=dict(size=24), x=0.5)
    )

    pie_div = pie_chart.to_html(full_html=False)

    return render_template('index.html',
                           headline_sentiments=headline_sentiments,
                           sentiment_counts=sentiment_counts,
                           pie_div=pie_div,
                           trending_keywords=trending_keywords,
                           line_trends=line_trends,
                           timeline=timeline)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

