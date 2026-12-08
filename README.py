# Flajolet-Martin-Algorithm
import hashlib
data = [10, 20, 30, 10, 40, 20, 50]
max_zero = 0

for x in data:
    h = bin(int(hashlib.sha256(str(x).encode()).hexdigest(), 16))[2:]
    zeros = len(h) - len(h.rstrip('0'))
    max_zero = max(max_zero, zeros)

print("Estimated distinct elements:", 2 ** max_zero)

#Bloom

from bitarray import bitarray
from hashlib import sha256

size = 20
bloom = bitarray(size)
bloom.setall(0)

def add(item):
    h = int(sha256(str(item).encode()).hexdigest(), 16)
    bloom[h % size] = 1

def check(item):
    h = int(sha256(str(item).encode()).hexdigest(), 16)
    return bloom[h % size] == 1

data = [10, 20, 30, 40]

for x in data:
    add(x)

print("20:", check(20))
print("50:", check(50))

#Map Reduce
from collections import Counter

text = "big data big analytics data science"

# Map Phase
words = text.split()

# Reduce Phase
word_count = Counter(words)

print("Word Count:")
for word, count in word_count.items():
    print(word, ":", count)
