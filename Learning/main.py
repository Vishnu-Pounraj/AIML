"""
Extract text from pdf.we use pymupdf package and fitz module.
"""
import fitz
"""
Extract text from the image Optical Character Recognition. 
we can use pytesseract and pillow package for images .
"""
import pytesseract
from PIL import Image

"""
NLTK means natural language Toolkit , used to work with human language data.
Tokenization , stemming and Lemmatization , Part-of-speech , stop word Removal
and Name entity Recognition.
"""

import nltk 

nltk.download("punkt")
nltk.download('punkt_tab')
nltk.download("stopwords")


# PDF extraction

pdf = "c:/Users/Vishnu/Desktop/VISHNU.P - PYTHON FULL STACK DEVELOPMENT.pdf"
pdf = fitz.open(pdf)

text = ""

for page in pdf:
    all_text = page.get_text()
    text += all_text
print(text)

# Extract text from Image .

img =Image.open("")

# all_text = pytesseract.image_to_string(img)
# print(all_text)

# NLP tokenizing 

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

all_text = text
all_text = all_text.lower()

tokenize = word_tokenize(all_text) 




