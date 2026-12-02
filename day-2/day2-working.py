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

# part 2 - i could use the same Counter trick, no?
from collections import Counter

f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-2/day2-input.txt', 'r')
content = f.read()
stops = list(content)
stops.insert(0,'r')
count = Counter(stops)
print(count)

# the logic gets really scruff when trying to account for if there's no stops for a specific letter.
# returning to sorting.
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

def sortFunc(e):
    return distances[e]

stops.sort(key=sortFunc)
dist = 0
for a, b in zip(stops, stops[1:]):
    if a == b:
        dist = dist + 6
    else:
        x = distances[a]
        y = distances[b]
        dist = dist + ((y - x) % 6)
print(dist)

# gave an answer too short - 5801.
# hunting for the mistake
# ah, I wasnt maximising jumps between letters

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

#get unique values from stops
stopslist = list(dict.fromkeys(stops))

#prepare some temp values
distancestemp = {}
reorderedlist = ['r']

#reduce distances to just stops in the actual stops list
for key, value in distances.items():
    if key in stopslist:
        distancestemp[key] = value

def reorderStops(n):  
    print(n)
    print(stopslist)
    print(distancestemp)
    if len(stopslist) == 1:
        return
    else:
        x = distancestemp[n]
        distancestemp.pop(n) 
        stopslist.remove(n)
        print(x)
        for i in stopslist:
            print("i = ",i)
            if ((distancestemp[i] - x) % 6) == max(((distancestemp[j] - x) % 6) for j in stopslist):
                y = i
        print(y)
        reorderedlist.append(y)
        reorderStops(y)
    
reorderStops('r')

print(reorderedlist)

def sortFunc(e):
    return distances[e]

stops.sort(key=sortFunc)
dist = 0
for a, b in zip(stops, stops[1:]):
    if a == b:
        dist = dist + 6
    else:
        x = distances[a]
        y = distances[b]
        dist = dist + ((y - x) % 6)
    print(a,b,dist)
print(dist)

#i spent ages unnecessarily writing a reoder function. 
#i can just flip the list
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
stoporder = {
    "r": 0,
    "v": 1,
    "b": 2,
    "g": 3,
    "y": 4,
    "o": 5 
}

def sortFunc(e):
    return stoporder[e]

stops.sort(key=sortFunc)
dist = 0
for a, b in zip(stops, stops[1:]):
    if a == b:
        dist = dist + 6
    else:
        x = distances[a]
        y = distances[b]
        dist = dist + ((y - x) % 6)
print(dist)