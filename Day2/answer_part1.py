pattern = "roygbv"

with open("input.txt", "r") as file:
    program = file.read()

pointer = 0
for code in program:
    pointer += 1
    while pattern[pointer % len(pattern)] != code:
        pointer += 1

print(pointer)