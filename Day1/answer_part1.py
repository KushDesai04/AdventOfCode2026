top_3: list[int] = []
counter: dict[int, int] = {}

with open("input.txt", "r") as file:
    data: list[str] = file.read().splitlines()

    for line in data:
        num = int(line)
        counter[num] = counter.get(num, 0) + 1
        top_3.sort(key=lambda x: counter.get(x)) # sort every time to ensure the lowest count is at index 0


        if num in top_3:
            continue

        if len(top_3) < 3:
            top_3.append(num)

        elif counter[num] > counter[top_3[0]]:
            top_3[0] = num

print(counter)
print(top_3)
print(top_3[0] * top_3[1] * top_3[2])