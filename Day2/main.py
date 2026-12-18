with open('Day2/input.txt') as file:
    for line in file:
        idRanges = (line.strip().split(','))


total = 0
for r in idRanges:
    s, e = int(r.split('-')[0]), int( r.split('-')[1])
    for n in range(s, e + 1):
        n = str(n)
        if n[:len(n)//2] == n[len(n)//2:]:
            total += int(n)


print("Task 1: ", total)