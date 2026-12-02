with open("2025\Day1\input.txt") as input:
    puzzleinput = input.read().split()

current_pos = 50
zeros = 0
for move in puzzleinput:
    direction, steps = move[0], int(move[1:])
    if direction == "L":
        current_pos = (current_pos - steps) % 100
        if current_pos == 0:
            zeros += 1
    else:
        current_pos = (current_pos + steps) % 100
        if current_pos == 0:
            zeros += 1

print(zeros)
