# import Counter
from collections import Counter

# open input file
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-1/day1-input.txt', 'r')

# split to individual lines
values = f.read().splitlines()

# count instances of each value
count = Counter(values)

# count everything (it's auto sorted)
counts = count.most_common()

#iterate 3 times for the bottom of the list of tuples, multiplying them together
i = 1
j = -3
while j < 0:
    i = i * int(counts[j][0])
    print(int(counts[j][0]), i, j)
    j = j + 1
print(i)
