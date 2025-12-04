# Read input file and remove empty lines
with open("input/input04.txt", "r") as f:
    map = f.readlines()
for i in range(len(map)):
    if len(map[i]) < 2: map.pop(i)
    if map[i][-1] == "\n": map[i] = map[i][:-1]

# Checking if dimensions are consistent
width = len(map[0])
for i in range(1, len(map)):
    if len(map[i]) != width:
        print (f"Line {i} has length {len(map[i])} but should have length {width}")
        exit()
height = len(map)

new_map = []
for i in range(height):
    new_map.append([])
    for j in range(width):
        new_map[i].append(".")

def check_position(array, x, y):
    x_from = max(0, x-1)
    x_to = min(len(array)-1, x+1)
    y_from = max(0, y-1)
    y_to = min(len(array[0])-1, y+1)
    counter = 0
    for i in range(x_from, x_to+1):
        for j in range(y_from, y_to+1):
            if array[i][j] == "@" and (i != x or j != y):
                counter += 1
    return counter

positions = 0
change = True
while change:
    change = False
    changes = 0
    for i in range(height):
        for j in range(width):
            new_map[i][j] = map[i][j]
            if map[i][j] != "@": continue
            neighbors = check_position(map, i, j)
            if neighbors < 4:
                positions += 1
                changes += 1
                new_map[i][j] = "."
                change = True
            # print (f"Position {i}, {j} has {neighbors} neighbors, total sum is {positions}")
    print (f"  Removed {changes} rolls of paper")
    map = new_map
print (f"{positions} rolls could be removed")
