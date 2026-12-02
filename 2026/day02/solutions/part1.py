with open("../input.txt", "r") as fp:
  instructions = list(fp.read().strip())


distTable = {}
pattern = "roygbv"
for i, start in enumerate(pattern):
    distTable[start] = {}
    for j, end in enumerate(pattern):
        forward = (j - i) % len(pattern)

        if forward == 0:
            forward = len(pattern)

        distTable[start][end] = forward


distance = 0
table = distTable['r']
for i, move in enumerate(instructions):
    distance += table[move]
    table = distTable[move]

print(distance)
