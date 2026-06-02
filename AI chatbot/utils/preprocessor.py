import nltk 
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string

nltk.download("punkt")
nltk.download("stopwords")

stop_words = set (stopwords.words("english"))

def preprocess_text(texts):
    text = texts.lower()
    text = " ".join(text.split())
    tokenized_words = word_tokenize(text)

    filtered_tokens=[]

    for word in tokenized_words:
        if word not in stop_words and word not in string.punctuation:
            filtered_tokens.append(word)
    cleaned_tokens = " ".join(filtered_tokens)
    return cleaned_tokens

