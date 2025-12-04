with open("input/input02.txt", "r") as f:
    lines = f.readlines()
line = lines[0]

ranges = line.split(",")
sum = 0
for r in ranges:
    start, end = r.split("-")
    for id in range(int(start), int(end)+1):
        #print (f"  Checking id {id}:")
        string = str(id)
        valid = True
        for i in range(1,len(string)//2+1):
            if len(string) % i == 0:
                #print (f"    {i}-digit pattern:")
                times = len(string) // i
                table = []
                for j in range(0,times):
                    table.append(string[i*j:i*(j+1)])
                    #print (f"      Pattern: {string[i*j:i*(j+1)]}")
                pattern = table[0]
                all_same = True
                for entry in table[1:]:
                    if entry != pattern:
                        all_same = False
                        #print (f"        {entry} != {pattern}")
                    #else:
                        #print (f"        {entry} == {pattern}")
                if all_same:
                    valid = False
                    #print (f"      Invalid!")
        if not valid:
            #print ("  ID {id} is invalid, adding.")
            sum += id
print(sum)

# 
