# opening and reading my input file
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-2/day2-input.txt', 'r')
content = f.read()
print(content)

# turning input into list - abandoned due to discovering zip()
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-2/day2-input.txt', 'r')
content = f.read()
stops = list(content)
distances = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}
dist = 0
z = 0
for i in stops:
    x = i
    z = z + 1
    y = stops[z]
    if x == y:
        dist = dist + 6
    else:
        n = distances[x]
        m = distances[y]
        dist = dist + ((m - n) % 6)
print(dist)

# turning input into list - abandoned due to discovering zip()
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-2/day2-input.txt', 'r')
content = f.read()
stops = list(content)
distances = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}
dist = 0
for a, b in zip(stops, stops[1:]):
    if a == b:
        dist = dist + 6
    else:
        x = distances[a]
        y = distances[b]
        dist = dist + ((y - x) % 6)
print(dist)

# apparently incorrect but also equal to someone else's answer.
# testing values
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-2/day2-input.txt', 'r')
content = f.read()
stops = list(content)
stops.insert(0,'r')
distances = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}
dist = 0
for a, b in zip(stops, stops[1:]):
    x = distances[a]
    y = distances[b]
    if x == y:
        z = 6
    else:
        z = (y-x)%6
    dist = dist + z
    print(a,b,x,y, " ",z," ",dist)
    
# it was missing the requirement that the starting position is 'r', not the first letter of stops.
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-2/day2-input.txt', 'r')
content = f.read()
stops = list(content)
stops.insert(0,'r')
distances = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}
dist = 0
for a, b in zip(stops, stops[1:]):
    if a == b:
        dist = dist + 6
    else:
        x = distances[a]
        y = distances[b]
        dist = dist + ((y - x) % 6)
print(dist)