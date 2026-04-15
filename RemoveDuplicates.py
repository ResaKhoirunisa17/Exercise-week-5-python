data = [1, 1, 2, 2, 4, 4, 5, 6]

unique = []
for number in data:
    if number not in unique:
        unique.append(number)

print(unique)