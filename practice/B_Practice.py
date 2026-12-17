sentence = "I like Python and I like machine learning"

words = sentence.split()
print(words)
word_count = {}
# print(type(word_count))

for word in words:
    word = word.lower()
    if word in word_count:
        word_count[word] += 1
        # debug
        # print(f"Word count in if {word_count}")
    else:
        word_count[word] = 1
        # debug
        # print(f"Word count in else {word_count}")
print(word_count)
 