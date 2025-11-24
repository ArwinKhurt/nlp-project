README — Natural Language Processing (NLP Program)

Title: NLP Python Program Using NLP Libraries
Libraries Used: NLTK, spaCy, TextBlob
Language: Python
IDE: VS Code

Overview

This project demonstrates basic Natural Language Processing (NLP) tasks using Python NLP libraries.
These tasks include:

Tokenization

Lemmatization

Sentiment Analysis

Part-of-Speech (POS) tagging

Named Entity Recognition (NER)

The goal is to show how computers process and understand human language.

Project Structure
nlp_project/
│── main.py
│── utils/
│     └── text_preprocess.py
│── samples/
│     └── example_text.txt
│── README.md

What Each File Does
main.py

Loads input text

Runs NLP functions

Displays results such as tokens, sentiment, POS tags, etc.

text_preprocess.py

Contains reusable NLP functions:

clean_text()

tokenize()

lemmatize()

get_sentiment()

extract_entities()

example_text.txt

Contains sample text to test the program

How to Install Libraries

Run:

pip install nltk
pip install spacy
pip install textblob
python -m textblob.download_corpora
python -m spacy download en_core_web_sm

How to Run

Open VS Code terminal and run:

python main.py

Expected Output Example
Tokens:
['The', 'quick', 'brown', 'fox']

Lemmas:
['the', 'quick', 'brown', 'fox']

Sentiment:
polarity = 0.15, subjectivity = 0.30

POS Tags:
[('The', 'DET'), ('fox', 'NOUN')]

Named Entities:
[('London', 'GPE')]

Explanation of NLP

NLP allows computers to understand and process human language.
This project covers:

✔ Tokenization

Splitting text into words or sentences.

✔ Lemmatization

Converting words to their root form.

✔ Sentiment Analysis

Determining if the text is positive, negative, or neutral.

✔ POS Tagging

Labeling words as nouns, verbs, adjectives, etc.

✔ Named Entity Recognition

Finding names of people, places, organizations, etc.

These tasks are fundamentals of NLP used in:

Chatbots

Search engines

Translation

Text classification

Spam detection
