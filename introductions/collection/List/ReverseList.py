numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]

print("Before reverse")
print(numbers)

# print(numbers[0])

stack = []

# use range len(numbers) to avoid List index out of range problem
# use // instead of / is becasue we want a floor result not a 0.123 result
# for i in range(len(numbers) // 2):
#     numbers[i], numbers[-1 - i] = numbers[-1 - i], numbers[i]

# revered = numbers.reverse()
print("After reverse:")
print(numbers)
