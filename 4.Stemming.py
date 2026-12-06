from nltk.stem import LancasterStemmer, PorterStemmer, SnowballStemmer

porter = PorterStemmer()
snowball = SnowballStemmer("english")
lancaster = LancasterStemmer()

words = ["playing", "played", "plays", "studies", "studying", "happiness"]

print(f"{'Word':12} | {'Porter':10} | {'Snowball':10} | {'Lancaster':10}")
print("-" * 52)

for w in words:
  p = porter.stem(w)
  s = snowball.stem(w)
  l = lancaster.stem(w)
  print(f"{w:12} | {p:10} | {s:10} | {l:10}")