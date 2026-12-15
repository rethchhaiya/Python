students = [
    {"id": 1, "name": "John", "age": 20, "score": 85},
    {"id": 2, "name": "Alice", "age": 19, "score": 92},
    {"id": 3, "name": "David", "age": 21, "score": 67},
    {"id": 4, "name": "Sarah", "age": 20, "score": 78},
    {"id": 5, "name": "Michael", "age": 22, "score": 95},
    {"id": 6, "name": "Emma", "age": 18, "score": 55},
    {"id": 7, "name": "James", "age": 21, "score": 88},
    {"id": 8, "name": "Sophia", "age": 19, "score": 73}
]

# print id name and score
# for i in students:
#     print(i["id"], i["name"], i["score"])


# count student
# count = 0
# for i in students:
#     count += 1
    
# print(f"There are {count} students")

# Find student with more than 80 score
# for i in students:
#     if i["score"] > 80:
#         print(i)

# calculate average
# for i in students:
#     print(i["score"] / 10)


# calculate student grade
for i in students:
    if i["score"] > 90:
        grade = "A"
        print(i["name"], ",grade: ", grade)
    elif i["score"] > 80:
        grade = "B"
        print(i["name"], ",grade: ", grade)
    elif i["score"] > 70:
        grade = "C"
        print(i["name"], ",grade: ", grade)
    elif i["score"] > 60:
        grade = "D"
        print(i["name"], ",grade: ", grade)
    elif i["score"] > 50:
        grade = "E"
        print(i["name"], ",grade: ", grade)
    else:
        grade = "F"
        print(i["name"], ",grade: ", grade)