with open('Day3/input.txt') as file:
    banks = []
    for line in file:
        banks.append(line.strip())

voltage = 0
for b in banks:
    highest = int(b[0])
    combo = int(b[0:2])
    for c in b[1:]:
        combo = max(highest * 10 + int(c), combo)
        highest = max(highest, int(c))
    voltage += int(combo)

print("Task 1: ", voltage)
    

