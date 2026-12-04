with open("../input.txt", "r") as fp:
    data = fp.read().strip().split("\n")


maxR = len(data)
maxC = len(data[0])

trees = []
for r in range(maxR):
    for c in range(maxC):
        if data[r][c] == "#":
            trees.append([r, c])


squares = 0
usedWings = []
for i, tree in enumerate(trees):
    candidates = trees[i + 1:]

    for candidate in candidates:
        rDif = candidate[0] - tree[0]
        cDif = candidate[1] - tree[1]

        # Try both 90-degree rotations.
        for rowOffset, colOffset in (
            (-cDif, rDif),
            (cDif, -rDif),
        ):
            wing = [
                tree[0] + rowOffset,
                tree[1] + colOffset,
            ]
            furthest = [
                candidate[0] + rowOffset,
                candidate[1] + colOffset,
            ]

            if wing not in trees:
                continue

            if furthest not in trees:
                continue

            square = sorted([
                tuple(tree),
                tuple(candidate),
                tuple(wing),
                tuple(furthest),
            ])

            if square in usedWings:
                continue

            usedWings.append(square)
            squares += 1


print(squares)
