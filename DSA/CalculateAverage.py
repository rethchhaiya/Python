def validate(numbers):
    # check if List is empty
    if not numbers:
        raise ValueError("The list is empty")
    for i in numbers:
        # if List contains value that has type != int and float block it
        if type(i) not in (int, float):
            raise TypeError(f"Not a number: {i!r}")
        if not 0 <= i <= 100:
            raise ValueError(f"Mark out of range: {i}")

def average(numbers):
        # call validate function
        validate(numbers)
        total = 0.00
        for i in numbers:
            # find total
            total += i
        # calulate average
        return total / len(numbers)

def avg_builtin(numbers):
    validate(numbers)
    expected = sum(numbers) / len(numbers)
    print(f"Average: {expected}")


numbers = [60, 75, 80, 90, 95]

# unusual case

# out of range value 
# numbers = [60, 75, 80, 90, 101]

# string value
# numbers = [60, 75, 80, 90, 95, "65"]

# negative value
# numbers = [-12, -45, -23, -67, -89]

# empty List
# numbers = []

print("Calculate average using user defind function")
print(f"Average: {average(numbers)}")

print("Calculate average using built-in function")
avg_builtin(numbers)
