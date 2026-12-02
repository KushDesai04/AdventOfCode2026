pattern = "roygbv"

counter = {char: 0 for char in pattern}

with open("input.txt", "r") as file:
    program = file.read()
    for char in program:
        counter[char] = counter[char] + 1

# furthest character from current
def furthest_chars(char) -> list[str]:
    index = pattern.index(char)
    chars = []
    for i in range(index, index - len(pattern), -1):
        chars.append(pattern[i % len(pattern)])
    return chars

pointer = 0
while any(item > 0 for item in counter.values()):
    chars = furthest_chars(pattern[pointer % len(pattern)])
    for c in chars:
        if counter[c] > 0:
            counter[c] = counter[c] - 1
            pointer += len(pattern) - chars.index(c)
            break
print(pointer)
