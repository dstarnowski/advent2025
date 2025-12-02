with open("input/input01.txt", "r") as f:
    lines = f.readlines()
    counter = 0
    position = 50
    for line in lines:
        if len(line) < 2: continue
        direction = line[0]
        steps = int(line[1:])
        if direction == "L":
            position -= steps
        elif direction == "R":
            position += steps
        position = position % 100
        if position == 0:
            counter += 1
print (f"Counter reached 0 {counter} times.")
