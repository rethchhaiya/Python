numbers = [
    12, 45, 23, 67, 89, 34, 56, 78, 90, 11,
    25, 48, 63, 72, 19, 38, 54, 81, 96, 27,
    42, 15, 69, 33, 87, 51, 74, 29, 61, 18,
    93, 36, 82, 47, 10, 65, 21, 58, 76, 39,
    84, 14, 97, 31, 55, 68, 24, 91, 43, 79,
    16, 62, 35, 88, 50, 73, 28, 95, 41, 66,
    13, 57, 80, 22, 99, 46, 70, 32, 85, 17,
    60, 37, 92, 49, 75, 20, 64, 30, 86, 53,
    44, 98, 26, 71, 40, 83, 52, 94, 59, 77,
    100, 8, 5, 3, 7, 2, 9, 4, 6, 1, 100
]

# numbers = []

# print(numbers)

numbers.sort()
print(numbers)

if not numbers:
    print("List is empty")
else:
    max = numbers[0]
    for i in numbers:
    # bug
    # max = numbers[0]

        if max < i:  # noqa: PLR1730
            max = i
    
    print(f'The biggest number is {max}')