import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

text = "Natural Language Processing helps computers understand human language."
tokens = word_tokenize(text)
stop_words = set(stopwords.words("english"))


clean_tokens = []
for w in tokens:
  word_lower = w.lower()
  if w.isalpha() and word_lower not in stop_words:
    clean_tokens.append(w)


print("Tokens:", tokens)
print("Clean Tokens:", clean_tokens)