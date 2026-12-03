# opening and reading my input file
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day1-input.txt', 'r')
content = f.read()
print(content)

# turning each line into a value
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day1-input.txt', 'r')
content = f.read().splitlines()
print(content)

# turning each line into a value and counting them
from collections import Counter

f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-1/day1-input.txt', 'r')
content = f.read().splitlines()
Counter(content)

# turning each line into a value, counting them, and taking the top 3.
from collections import Counter

f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-1/day1-input.txt', 'r')
values = f.read().splitlines()
count = Counter(values)
count.most_common(3)

# turning each line into a value, counting them, taking the top 3, and multiplying them together
from collections import Counter

f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-1/day1-input.txt', 'r')
values = f.read().splitlines()
count = Counter(values)
topthree = count.most_common(3)
i = 1
for key, value in topthree:
    i = i * int(key)
print(i)

#unnecessary streamlining
from collections import Counter

values = Counter(open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-1/day1-input.txt', 'r').read().splitlines()).most_common(3)
i = 1
for key, value in topthree:
    i = i * int(key)
print(i)

#p2
from collections import Counter

f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-1/day1-input.txt', 'r')
values = f.read().splitlines()
count = Counter(values)
counts = count.most_common()
i = 1
j = -3
while j < 0:
    i = i * int(counts[j][0])
    print(int(counts[j][0]), i, j)
    j = j + 1
print(i)
