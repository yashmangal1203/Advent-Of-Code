with open(r"2026\Day1\input.txt") as input:
    puzzleinput = input.read().split()

count = {}

for num in puzzleinput:
    if not count.get(num, 0):
        count[num] = 0

    count[num] += 1

sorted_dict = {}

for key in sorted(count, key=lambda item: count[item], reverse=True):
    sorted_dict[key] = count[key]

product = 1

for key in list(sorted_dict)[-3:]:
    product *= int(key)


print(product)
