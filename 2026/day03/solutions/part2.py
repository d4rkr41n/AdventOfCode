with open("../input.txt", "r") as fp:
    grid = fp.read().strip().splitlines()

tree_positions = [
    (row, col)
    for row, line in enumerate(grid)
    for col, cell in enumerate(line)
    if cell == "#"
]

tree_position_set = set(tree_positions)
square_count = 0

# Try trees as diagonals
for first_index, first_corner in enumerate(tree_positions):
    first_row, first_col = first_corner

    for second_index in range(first_index + 1, len(tree_positions)):
        opposite_corner = tree_positions[second_index]
        opposite_row, opposite_col = opposite_corner

        row_delta = opposite_row - first_row
        col_delta = opposite_col - first_col

        # Choose which diagonal to use, prefer the vertical & +
        use_this_diagonal = (
            row_delta > abs(col_delta)
            or (row_delta == abs(col_delta) and col_delta > 0)
        )
        if not use_this_diagonal:
            continue

        # Find the other corners by going to the midpoint and rotating
        if (first_row + opposite_row - col_delta) % 2 != 0:
            continue
        if (first_col + opposite_col + row_delta) % 2 != 0:
            continue

        first_other_corner = (
            (first_row + opposite_row - col_delta) // 2,
            (first_col + opposite_col + row_delta) // 2,
        )
        second_other_corner = (
            (first_row + opposite_row + col_delta) // 2,
            (first_col + opposite_col - row_delta) // 2,
        )

        if (first_other_corner in tree_position_set
                and second_other_corner in tree_position_set):
            square_count += 1

print(square_count)
