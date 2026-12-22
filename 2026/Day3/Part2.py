trees = []
with open(r"2026\Day3\input.txt", "r") as f:
    trees = [ln.rstrip() for ln in f]

squares = 0
n_rows = len(trees)
n_cols = len(trees[0])
for i in range(n_rows):
    for j in range(n_cols):
        k = 1
        while i + k < n_rows and j + k < n_cols:
            for l in range(k):
                if (
                    trees[i][j + l] == "#"
                    and trees[i + k - l][j] == "#"
                    and trees[i + l][j + k] == "#"
                    and trees[i + k][j + k - l] == "#"
                ):
                    squares += 1
            k += 1


print(squares)
