# open input file
f = open('C:/Users/jonat/Documents/GitHub/advent-of-code-2026/day-3/day3-input.txt', 'r')

# split to individual lines
lines = f.read().splitlines()

# first get a list of all tree positions
row_counter = 0
tree_positions = []

for x in lines:
    # convert each row into a list of single characters
    row = list(x)
    col_counter = 0
    
    # check if each position contains a tree
    # if it does contain a tree, add the x & y to a list of lists
    for y in row:
        if y == '#':
            tree_positions.append([row_counter,col_counter])
        col_counter = col_counter + 1
    row_counter = row_counter + 1  

# then we look for squares
# for each tree we first check if there's a tree on the same row
square_counter = 0
for c1 in tree_positions:
    # note the details of the initial tree
    l1 = list(c1)
    x1 = l1[0]
    y1 = l1[1]
    
    for c2 in tree_positions:
        # note the details of the second tree and the horizontal difference from the first tree
        l2 = list(c2) 
        x2 = l2[0]
        y2 = l2[1]
        d1 = y2 - y1
        
        #check they aren't the same and they're on the same row and we're not repeating previous tests
        if c1 != c2 and x1 == x2 and y1 < y2:
            for c3 in tree_positions:
                # note the details of the third tree and the vertical difference from the first tree
                l3 = list(c3)
                x3 = l3[0]
                y3 = l3[1]
                d2 = x3 - x1
                
                #check they aren't the same and they're on the same column and we're not repeating previous tests
                if c1 != c3 and y1 == y3 and x1 < x3 and d1 == d2:
                    for c4 in tree_positions:
                        # note the details of the fourth tree and the vertical difference from the second tree
                        l4 = list(c4)
                        x4 = l4[0]
                        y4 = l4[1]
                        d3 = x4 - x2
                        
                        #check they aren't the same and they're on the same column and we're not repeating previous tests
                        if c2 != c4 and y2 == y4 and x2 < x4 and d1 == d3:

                            #if all tests pass, it's a square and we up the counter!
                            square_counter = square_counter + 1
                            
print(square_counter)
                    
