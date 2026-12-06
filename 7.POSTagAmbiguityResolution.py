# Solve according to the lab mid question

words = ["can", "fish"]
tags = ["N", "V"]

# Transition probabilities: P(current_tag | previous_tag)
transition = {
    "START": {"N": 0.4, "V": 0.6},
    "N": {"N": 0.3, "V": 0.7},
    "V": {"N": 0.8, "V": 0.2},
}

# Emission probabilities: P(word | tag)
emission = {
    "N": {"can": 0.2, "fish": 0.7},
    "V": {"can": 0.6, "fish": 0.3},
}

best_seq = None
best_prob = -1.0

# সম্ভাব্য সব ২-ট্যাগ সিকোয়েন্স যাচাই করা
for t1 in tags:
  for t2 in tags:
    p_t1 = transition["START"][t1] * emission[t1][words[0]]
    p_t2 = transition[t1][t2] * emission[t2][words[1]]
    total_prob = p_t1 * p_t2

    print(f"Sequence ({t1}, {t2}) -> Probability: {total_prob:.6f}")

    if total_prob > best_prob:
      best_prob = total_prob
      best_seq = (t1, t2)

print("\nWords:", words)
print("Best POS Tags:", best_seq)
print("Highest Probability:", round(best_prob, 6))