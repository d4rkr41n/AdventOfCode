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


"""
This section is a little confusing / shortcutty...
You can assume that we will always make the jump if there is a same letter
So an r > r is always gonna give 6.

This means we can just multiply the occurance count by 6 and subtract one because we need to
transition to smaller bridges later and that last jump wont be 6 (Except for r because we start there)
"""

hashmap = {}
for move in instructions:
    hashmap[move] = hashmap.get(move,0) + 1

# Start with 6 because we can assume we have an r (confirmed by looking at input.txt)
total = 6
pattern = "rvbgyo"
for i, point in enumerate(pattern):
    total += max(0, (hashmap.get(point, 0)-1)*6)

    """
    Now we add the differences for the bridges
    For eksempel: an r to b bridge is 4 and then a b to y bridge is 4
    We can use the lookup distTable from part one for this
    """
    table = distTable[point]
    for j in pattern[i+1:]:
        if hashmap.get(j, None) and hashmap.get(point, None):
            total += table[j]
            break

print(total)
