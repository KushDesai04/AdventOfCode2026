""" Couldn't figure out a good way to keep track of the bottom three numbers :( """

counter: dict[int, int] = {}

with open("input.txt", "r") as file:
    data: list[str] = file.read().splitlines()

    for line in data:
        num = int(line)
        counter[num] = counter.get(num, 0) + 1

    counter = dict(sorted(counter.items(), key=lambda x: x[1])) # sort every time to ensure the lowest count is at index 0
    lowest_three = list(counter.keys())[0: 3]


print(counter)
print(lowest_three)
print(lowest_three[0] * lowest_three[1] * lowest_three[2])
