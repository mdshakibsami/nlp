from nltk.corpus import cmudict

pron_dict = cmudict.dict()

words = ["hello", "computer", "python", "knight"]

for w in words:
  phonemes = pron_dict.get(w.lower())
  
  print("Word:", w)
  if phonemes:
    print("Phonemes:", phonemes[0])
  else:
    print("Phonemes: Not found in CMU dictionary")
  print("-" * 40)