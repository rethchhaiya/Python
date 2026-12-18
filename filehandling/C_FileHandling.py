from pathlib import Path

file_path = Path(__file__).parent/"file/sample.txt"

def count_word_and_line(filename):
    try:
        with open(filename, 'r') as file:
            lines = file.readline()
            # count how many line of the data in file
            line_count = len(lines)
            # count how many word of the data contains in file
            word_count = sum(len(line.split()) for line in lines)

            print(f"Number of line: {line_count}")
            print(f"Number of word: {word_count}")

    except FileNotFoundError:
        print("File not found")

count_word_and_line(file_path)