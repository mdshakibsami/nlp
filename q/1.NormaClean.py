import re
from nltk.tokenize import word_tokenize

sample_text = "Hello, this is Dr. Das. My phone number is 01721000123, and my date of birth is 19-11-1980."

tokens = word_tokenize(sample_text)


cleaned_tokens = [
    token.lower() for token in tokens if re.fullmatch(r"[A-Za-z0-9-]+", token)
]
normalized_text = " ".join(cleaned_tokens)

print("Normalized Text:")
print(normalized_text)