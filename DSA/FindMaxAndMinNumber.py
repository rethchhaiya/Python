

def find_max_min(numbers):

    if len(numbers) == 0:
        raise ValueError("The List is empty")
    largest = numbers[0]
    smallest = numbers[0]
    for i in numbers:
        if i > largest:
            largest = i
        else:
            smallest = i
    return smallest, largest

# Test usuall case 
numbers = [7, 2, 9, 4, 1]

# Test unusual case  
# assert find_max_min([7, 2, 9, 4, 1]) == (1, 9)
# assert find_max_min([5]) == (5, 5)
# assert find_max_min([-3, -10, -1]) == (-10, -1)
# assert find_max_min([4, 4, 4]) == (4, 4)
# assert find_max_min([2.5, -0.5, 3]) == (-0.5, 3)

# try:
#     find_max_min([])
#     print("Empty list test failed")
# except ValueError:
#     print("All tests passed")

print(f"The smallest number and the largest is: {find_max_min(numbers)}")