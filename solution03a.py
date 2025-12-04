with open("input/input03.txt", "r") as f:
    arrays = f.readlines()
for i in range(len(arrays)):
    if len(arrays[i]) < 2: arrays.pop(i)

def find_max_position(array, position=0, end=0):
    if end==0: end = len(array)
    max_digit = " "
    for current_position in range(position, end):
        if array[current_position] > max_digit:
            max_digit = array[current_position]
            max_position = current_position
    return max_position

total_joltage2 = 0
total_joltage12 = 0

for array in arrays:
    if array[-1] == "\n": array = array[:-1]
    # Calculate joltage 2
    max0 = find_max_position(array, 0, len(array)-1)
    max1 = find_max_position(array, max0+1)
    joltage2 = 10*int(array[max0]) + int(array[max1])
    total_joltage2 += joltage2
    # Calculate joltage 12
    max = []
    max.append(find_max_position(array, 0, len(array)-11))
    joltage12 = int(array[max[0]])*10**11
    print (f"Array: {array} with length {len(array)}")
    print (f"Max0: {max[0]}")
    print (f"Joltage12: {joltage12}")
    for i in range(1, 12):
        print (f"Finding max{i} from {max[i-1]+1} to {len(array)-11+i}")
        max.append(find_max_position(array, max[i-1]+1, len(array)-11+i))
        print (f"Max{i}: {max[i]}")
        joltage12 += int(array[max[i]])*10**(11-i)
        print (f"Joltage12: {joltage12}")
    total_joltage12 += joltage12


print (f"Total joltage 2: {total_joltage2}")
print (f"Total joltage 12: {total_joltage12}")
