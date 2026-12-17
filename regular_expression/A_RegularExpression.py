import re

text = "Contact me at 123-456-7890"
print("Text: ", text)
# syntax
# re.sub(pattern, replace, string)
updated_text = re.sub(r'\d', 'x', text)

print("Replace with x:", updated_text)

# syntax 
# re.findall(pattern, string)
# d = mean for digit and d+ mean 1 more in a row\
# r = mean raw string
digit = re.findall(r'\d+', text)
print("Findall:", digit)

# this output a seperate string
print('a\nb') # a and b

# output raw string
print(r'a\nb') # a\nb it still the same that is how r(raw string) works

s = "Python is a popular programming language"

a = "I have 25 books and 10 notebooks"

# not found
# res = re.search('Contact', s)

# res = re.search('Python', text)
res = re.search(r'books', a)

# print(res)

if res:
    print("Pattern found")
    print(res.group()) # return the match text or number we want to search for
    print(res.start()) # use when we want to know where the words start
    print(res.end()) # use when we want to know where the words end
else:
    print("Pattern not found")

