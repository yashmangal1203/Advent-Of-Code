import itertools

with open(r"2026\Day2\input.txt") as input:
    puzzleinput = input.read().strip()

steps = {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6}

puzzleinput = sorted(puzzleinput, key=lambda x: steps[x], reverse=True)

cycle_program_letter = {"r": "oygbvr", "o": "ygbvro", "y": "gbvroy", "g": "bvroyg", "b": "vroygb", "v": "roygbv"}

distance = 1
current_distance = 0
starting_letter = "r"

for i in puzzleinput:
    for j in itertools.cycle(cycle_program_letter[starting_letter]):
        if i == j:
            distance += current_distance
            current_distance = 1
            starting_letter = i
            break
        else:
            current_distance += 1


print(distance)
