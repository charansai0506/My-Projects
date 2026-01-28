import nltk
from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist
from nltk.corpus import stopwords
import string
def word_analysis(text):
    words=word_tokenize(text.lower())
    stop_words=set(stopwords.words('english'))
    words=[word for word in words if word not in stop_words and word not in string.punctuation]
    print(words)
word_analysis("This is a sample text, showing off the stop words filtration.")