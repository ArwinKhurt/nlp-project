from textblob import TextBlob

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    print("Polarity Score:", polarity)

    if polarity > 0:
        print("Sentiment: Positive")
    elif polarity < 0:
        print("Sentiment: Negative")
    else:
        print("Sentiment: Neutral")
