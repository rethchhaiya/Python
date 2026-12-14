# Set can not contain duplicate element
# Set is used to check the duplicate element
number = {1, 2, 3, 4, 5, 6, 7}
# We can use add() to add a new element into a set
print("Before add new element")
print(number)
number.add(10)

print("After add new element")
print(number)

# if we add a duplicate value Set will only pick one to show and delete the duplicate one
# number.add(2)

# if we want to create an empty set:
# empty_set = set()

print("Before remove")
# if we want to remove element from Set we use remove()
print(number)
number.remove(1)

print("After remove")
print(number)

# Set allow us output more than one set at a time but for duplicate element is get deleted
set1 = {1, 2, 3}
set2 = {3, 4, 5}

print("Set1:")
print(set1)
print("Set2:")
print(set2)
print("Show both Set")

# print both set
print(set1 | set2)

# Intersection: instead of delete the duplicate element it show the duplicate one
print("Show duplicate element")
print(set1 & set2)

# Difference use to show the differene for only one set not both set
# if set contain duplication element it will ignore and it only output only element from the first set 
print(set.difference(set1,set2))

# for a shorter sytax
# print(set1 - set2)


person = {"name": "Reth Chhaiya", "age": "18", "grade": "Y2", "personality": "Lazy", "status": "Single"}
print(person)

# Syntax to add new key and value
person["address"] = "Phnom Penh"
print(person)

# to update dictionary we need to use its key
person["personality"] = "try to do better"
print(person)

# Syntax to check if key exist
if "status" in person:
    # Use pop function with a key we want to delete to delete element
    person.pop("status")

print(person)