
# basic exception for file handling
 
try:
    with open('/demo', 'r') as file:
        text = file.read()

except FileNotFoundError:
    print("File not found")