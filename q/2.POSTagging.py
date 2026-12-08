from nltk import pos_tag
from nltk.tokenize import word_tokenize

sample_sentence = "Jatiya Kabi Kazi Nazrul Islam University is a beautiful public university named after our national poet."


def get_pos_category(pos_tag_label):
  if pos_tag_label.startswith("NN"):
    return "Noun"
  if pos_tag_label.startswith("VB"):
    return "Verb"
  if pos_tag_label.startswith("JJ"):
    return "Adjective"
  if pos_tag_label.startswith("RB"):
    return "Adverb"
  if pos_tag_label.startswith("PRP"):
    return "Pronoun"
  if pos_tag_label == "DT":
    return "Determiner"
  if pos_tag_label == "IN":
    return "Preposition"
  return "Other"


# Tokenize sentence and assign POS tags
word_tokens = word_tokenize(sample_sentence)
tagged_words = pos_tag(word_tokens)

print(f"{'Word':<22} {'POS Tag':<10} {'Category'}")
print("-" * 45)
for word, tag in tagged_words:
  category = get_pos_category(tag)
  print(f"{word:<22} {tag:<10} {category}")