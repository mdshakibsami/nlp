from datetime import datetime
import re
from nltk.tokenize import word_tokenize

sample_text = "Welcome to Jatiya Kabi Kazi Nazrul Islam University. Our next international conference on computer science will take place on 14-11-2027."


cleaned_tokens = []
for token in word_tokenize(sample_text):
  if re.fullmatch(r"\d{2}-\d{2}-\d{4}", token):
    try:
      cleaned_tokens.append(
          datetime.strptime(token, "%d-%m-%Y").strftime("%Y-%m-%d")
      )
    except ValueError:
      cleaned_tokens.append("INVALID_DATE")
  elif token.isalnum():
    cleaned_tokens.append(token.lower())

print(" ".join(cleaned_tokens))