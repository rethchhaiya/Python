
import re  # noqa: I001

def clean_text(text):
    # remove unwanted characters
    # ^ = not these character 
    # \w = letter, number, underscore
    # \s = whitespace
    text = re.sub(r"[^\w\s]", "", text)

    print("Text after remove unwanted characters: ", text)
    print("Text after split: ", text.split())
    text = " ".join(text.split())

    print("Text after join: ", text)

    # convert all the uppercase character into a lowercase(A -> a)
    return text.lower()

input_text = "   Hello, World.!!! Welcome to Python, dvasfscvsdf wfsdvwsv Programming....   "

print("Text before clean")
print(input_text)

print("Text after clean")
print(clean_text(input_text))