import nltk
import re
import string  
# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
#Input text
text = """Full Name: Trần Thị Hiếu Thảo. Hometown:  Ho Chi Minh City. Hobbies: Travelling, reading fiction novel and listening to music Personality: Friendly, creative, and generous. Favorite Quote: “No pain no gain " .Hang is my closest friend whom I have known since high school. She is an incredibly kind and reliable person who always listens to my problems. In her free time, she is a big fan of playing football and photography. We share many common interests, especially when it comes to technology and coding. "I feel very lucky to have such a supportive and talented friend by my side."""
print("Original Text:", text)
print ("-"*50)
#tokenization
tokens = word_tokenize(text)
print("Tokens:", tokens)
print ("-"*50)
# lowercasing
lower_tokens = [token.lower() for token in tokens]
print("Lowercase Tokens:", lower_tokens)
print ("-"*50)
#stopword removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [token for token in lower_tokens if token not in stop_words]
print("Filtered Tokens (Stopwords Removed):", filtered_tokens)
print ("-"*50)
#punctuation removal
punctuation_tokens = [token for token in filtered_tokens if token not in string.punctuation]
print("Punctuation Removed Tokens:", punctuation_tokens)
print ("-"*50)
#stemming
stemmer = PorterStemmer()
stemmed_tokens = [stemmer.stem(token) for token in filtered_tokens]
print("Stemmed Tokens:", stemmed_tokens)
print ("-"*50)