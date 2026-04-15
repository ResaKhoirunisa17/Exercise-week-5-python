data = [9, 100, 101, 88, 3, 7]

largest = data[0]
second = data[0]

for number in data:
    if number > largest:
        second = largest
        largest = number
    elif number > second and number != largest:
        second = number

print("The second largest number is:", second)