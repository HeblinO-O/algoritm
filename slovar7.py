text = "москва казань москва".split()
frequency = {}
for word in text:
    frequency[word] = frequency.get(word, 0) + 1
for word, count in frequency.items():
    print(word, count)