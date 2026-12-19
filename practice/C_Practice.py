from pathlib import Path

copy_from = Path(__file__).parent/"C_copy_from.txt"
copy_to = Path(__file__).parent/"C_copy_to.txt"

def copy_to_another_file(source, destination):
    try:
        with open(source, 'r') as file:
            text = file.read()
        with open(destination, 'w') as file:
            file.write(text)
        print(text)
    except FileNotFoundError:
        print("File not found")

copy_to_another_file(copy_from, copy_to)
