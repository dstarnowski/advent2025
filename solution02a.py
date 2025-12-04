with open("input/input02.txt", "r") as f:
    lines = f.readlines()
line = lines[0]

ranges = line.split(",")
sum = 0
for r in ranges:
    start, end = r.split("-")
    for i in range(int(start), int(end)+1):
        string = str(i)
        if len(string) % 2 == 0:
            if string[:len(string)//2] == string[len(string)//2:]:
                sum += i
print(sum)