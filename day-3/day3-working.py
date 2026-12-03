## starting point
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-3/day3-input.txt', 'r')

# split to individual lines
# each line is the row value
lines = f.read().splitlines()
print(lines[0])

#x = row value
row_counter = 0
for x in lines:
    #convet each row into a list of sinngle characters
    #these are the column values, y
    row = list(x)
    
    col_counter = 0
    for y in row:
        if y == '#':
            print("tree at ", row_counter, col_counter, " - proof: ", y)
        col_counter = col_counter + 1
    row_counter = row_counter + 1  
    
    
## so we can get all co-ords for all trees.
## but how to compare these with each other

f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-3/day3-input.txt', 'r')

# split to individual lines
# each line is the row value
lines = f.read().splitlines()

#x = row value
row_counter = 0
tree_positions = []
for x in lines:
    #convet each row into a list of sinngle characters
    #these are the column values, y
    row = list(x)
    
    col_counter = 0
    for y in row:
        if y == '#':
            tree_positions.append([row_counter,col_counter])
        col_counter = col_counter + 1
    row_counter = row_counter + 1  
print(tree_positions)

square_counter = 0
for c1 in tree_positions:
    #check for tree on same row
    l1 = list(c1)
    x1 = l1[0]
    y1 = l1[1]
    for c2 in tree_positions:
        l2 = list(c2)
        x2 = l2[0]
        y2 = l2[1]
        d1 = y2 - y1
        #check they aren't the same and they're on the same row and we're not repeating previous tests
        if c1 != c2 and x1 == x2 and y1 < y2:
            for c3 in tree_positions:
                l3 = list(c3)
                x3 = l3[0]
                y3 = l3[1]
                d2 = x3 - x1
                if c1 != c3 and y1 == y3 and x1 < x3 and d1 == d2:
                    for c4 in tree_positions:
                        l4 = list(c4)
                        x4 = l4[0]
                        y4 = l4[1]
                        d3 = x4 - x2
                        if c2 != c4 and y2 == y4 and x2 < x4 and d1 == d3:
                            print(c1,c2,c3,c4,d1,d2,d3)
                            square_counter = square_counter + 1
                            
print(square_counter)
                    
