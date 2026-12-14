sentence = input("Enter sentence: ")

words = sentence.split()

# type as dictionary
word_count = {}
# print(type(word_count))
for word in words:
    word = word.lower()
    if word in word_count:
        word_count[word] += 1

        # debug
        # print(type(word_count))
        # print(word_count)
    else:
        word_count[word] = 1

    print(word_count)