text = [
    "4chan is good for creativity",
    "There is bad and toxic behavior",
    "Some discussions are useful"
]

for t in text:
    words = t.lower().split()
    score = 0
    
    for w in words:
        if w in ["good", "useful", "creative"]:
            score += 1
        elif w in ["bad", "toxic"]:
            score -= 1

    print("\nText:", t)
    print("Score:", score)
