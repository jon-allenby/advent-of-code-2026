# import Counter
from collections import Counter

# open input file
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-1/day1-input.txt', 'r')

# split to individual lines
values = f.read().splitlines()

# count instances of each value
count = Counter(values)

# take the top 3 most frequent counts (pretty sure the count is already sorted desc but hey-ho)
topthree = count.most_common(3)

#iterate multiplying them together
i = 1
for key, value in topthree:
    i = i * int(key)
print(i)