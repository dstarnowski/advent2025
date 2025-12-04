with open("input/input01.txt", "r") as f:
    lines = f.readlines()
    counter = 0
    position = 50
    for line in lines:
        start = position
        if len(line) < 2: continue
        direction = line[0]
        steps = int(line[1:])
        if direction == "L":
            position -= steps
        elif direction == "R":
            position += steps
        direction = 0
        while position not in range(0,100):
            if position < 0:
                position = 100 + position
                counter += 1
                direction = -1
            elif position > 100:
                position = position - 100
                counter += 1
                direction = 1
            elif position == 100:
                position = 0
                direction = 1
        if position == 0:
            counter += 1
        if direction < 0 and start == 0:
            counter -= 1
print (f"Counter reached 0 {counter} times.")
