trees = []
with open(r"2026\Day3\input.txt", "r") as f:
    trees = [ln.rstrip() for ln in f]

squares = 0
n_rows = len(trees)
n_cols = len(trees[0])
for i in range(n_rows):
    for j in range(n_cols):
        if trees[i][j] == "#":
            k = 1
            while i + k < n_rows and j + k < n_cols:
                if trees[i][j + k] == "#" and trees[i + k][j] == "#" and trees[i + k][j + k] == "#":
                    squares += 1
                k += 1


print(squares)
