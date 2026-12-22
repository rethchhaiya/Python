
from pathlib import Path

file_path = Path(__file__).parent/"file"/"fruit.txt"

def write_to_file(filename, items):
    try:
        with open(filename, 'w') as file:
            for item in items:  # noqa: FURB122
                file.write(item + '\n')
    except FileNotFoundError:
        print("File not found")


def read_from_file(filename):
    try:
        with open(filename, 'r') as file:
            text = file.read()
            print(text)
    except FileNotFoundError:
        print("File not found")

fruits = ["Apple", "Banana", "Cherry", "Dates"]

write_to_file(file_path, fruits)

read_from_file(file_path)