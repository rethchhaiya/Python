
# combind multiple value
x, y ,z = "Orange" , "Banana", "Mango"

# print(x)
# print(y)
# print(z)

x = y = z = "hello world"
print(x)

fruit = ["", "Banana", ""]
# fruit = ["Apple", "Banana", "cherry"]

x, y, z = fruit

print(x)
print(y)
print(z)

name = "Dara"
age = 18

# error
# print("Name: " + name + "Age: " + age)

# This is ignore all the type and print it all
print(f"{name} : {age}")