Project 4 

import random
import matplotlib.pyplot as plt

# Generate random memory accesses
def generate_memory_access(n=100):
    return [random.randint(0, 50) for _ in range(n)]

# Direct Mapping Cache
def direct_mapping(cache_size, memory_access):
    cache = [-1] * cache_size
    hits = 0
    misses = 0

    for block in memory_access:
        index = block % cache_size
        if cache[index] == block:
            hits += 1
        else:
            misses += 1
            cache[index] = block

    return hits, misses

# Fully Associative Cache (FIFO)
def fully_associative(cache_size, memory_access):
    cache = []
    hits = 0
    misses = 0

    for block in memory_access:
        if block in cache:
            hits += 1
        else:
            misses += 1
            if len(cache) < cache_size:
                cache.append(block)
            else:
                cache.pop(0)
                cache.append(block)

    return hits, misses

# Simulation
cache_sizes = [4, 8, 16]
memory_access = generate_memory_access(200)

direct_hits = []
assoc_hits = []

for size in cache_sizes:
    h1, m1 = direct_mapping(size, memory_access)
    h2, m2 = fully_associative(size, memory_access)

    direct_hits.append(h1)
    assoc_hits.append(h2)

# Plot Graph
plt.plot(cache_sizes, direct_hits, marker='o', label='Direct Mapping')
plt.plot(cache_sizes, assoc_hits, marker='o', label='Fully Associative')

plt.xlabel("Cache Size")
plt.ylabel("Number of Hits")
plt.title("Cache Performance Comparison")
plt.legend()
plt.grid()

plt.show()
