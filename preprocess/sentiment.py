# preprocess/sentiment.py
from nltk.sentiment import SentimentIntensityAnalyzer

_sia = SentimentIntensityAnalyzer()

def analyze_sentiment(text: str):
    if not text:
        return {"label": "neutral", "score": 0.0}

    scores = _sia.polarity_scores(text)
    compound = scores["compound"]
    if compound >= 0.05:
        label = "positive"
    elif compound <= -0.05:
        label = "negative"
    else:
        label = "neutral"

    return {
        "label": label,
        "score": compound,
        "raw": scores,
    }
