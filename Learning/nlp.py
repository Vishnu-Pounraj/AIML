import nltk

nltk.download("punkt")
nltk.download('punkt_tab')
nltk.download("stopwords")

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords


text = "My name is Vishnu."
text = text.lower()

tokens = word_tokenize(text)

stopwords = set(stopwords.words("english"))

filtered_words =[]

for word in tokens:
    if word not in stopwords:
        filtered_words.append(word)

print(filtered_words)