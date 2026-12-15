sentence = "My name is Reth Chhaiya"

words = sentence.split()

print(words)

# use join when after we split the sentence to word and we want to add something between those words 
print(" ".join(words))
# print("#".join(words))
# print("/".join(words))
# print("|".join(words))

# replace() is used to replace a specific potion of word or number
# syntax replace(where we want to replace, "what we want to replace with")

text = "I love Java"
print("Before replace")
print(text)

after_replace = text.replace("Java", "Python")

print("After replace")
print(after_replace)

# strip is use to remove unwanted space at the beginning and the end of sentence or word
text1 = "     My name is Reth Chhaiya     "
print(text1)
print(text1.strip())