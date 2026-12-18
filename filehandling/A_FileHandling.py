from pathlib import Path

file_path = Path(__file__).parent/"file/sample.txt"

####################################
#           important              #
####################################

# using with keyword to handle the file, it is a syntax we need to use to be able to (read, write, update, delete, data from file)

# read data from file
with open(file_path, 'r') as file:
    content = file.read()
    print(content)

with open(file_path, 'r') as file:
    # use .readline() to read a the first line of the file
    # we can use it to read multifle line with a loop
    content = file.readline()
    print(content)

text = "The quick brown fox jumps over the lazy dog while the morning sun rises above the quiet hills. A gentle breeze moves through the tall grass, carrying the scent of rain from a distant storm. Somewhere in the valley, a river winds its way toward the sea, passing old stone bridges and small villages where people are just beginning their day."


# add data to file
with open(file_path, 'w') as file:
    file.write(text)