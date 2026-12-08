# Flajolet-Martin-Algorithm
import hashlib
data = [10, 20, 30, 10, 40, 20, 50]
max_zero = 0

for x in data:
    h = bin(int(hashlib.sha256(str(x).encode()).hexdigest(), 16))[2:]
    zeros = len(h) - len(h.rstrip('0'))
    max_zero = max(max_zero, zeros)

print("Estimated distinct elements:", 2 ** max_zero)
