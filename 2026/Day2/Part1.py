import itertools

with open(r"2026\Day2\input.txt") as input:
    puzzleinput = input.read().strip()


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
