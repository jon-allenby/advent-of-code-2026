# open the input file and read the contents
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-2/day2-input.txt', 'r')
content = f.read()

# convert to a list
stops = list(content)

# insert the starting point to the top of the list
stops.insert(0,'r')

# define initial distances
distances = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

# set starting distance
dist = 0

# iterate through adding the stops together
# if a matching stop then dist = 6, else take destination - start mod 6 for the distance
for a, b in zip(stops, stops[1:]):
    if a == b:
        dist = dist + 6
    else:
        x = distances[a]
        y = distances[b]
        dist = dist + ((y - x) % 6)
print(dist)