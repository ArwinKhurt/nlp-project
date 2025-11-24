import spacy

nlp = spacy.load("en_core_web_sm")

def pos_and_lemmas(text):
    doc = nlp(text)
    for token in doc:
        print(f"{token.text:12} | POS: {token.pos_:8} | Lemma: {token.lemma_}")
