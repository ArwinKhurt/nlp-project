from text_cleaning import clean_text
from sentiment_analysis import analyze_sentiment
from pos_lemmatizer import pos_and_lemmas

text = input("Enter a sentence: ")

print("\n=== TEXT CLEANING ===")
clean_text(text)

print("\n=== SENTIMENT ANALYSIS ===")
analyze_sentiment(text)

print("\n=== POS TAGGING + LEMMATIZATION ===")
pos_and_lemmas(text)
