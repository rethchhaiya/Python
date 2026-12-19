import csv
import random
from pathlib import Path

data_file = Path(__file__).parent/"D_students.csv"
train_file = Path(__file__).parent/"G_train.csv"
test_file = Path(__file__).parent/"G_test.csv"


def load_csv(filename):
    rows = []
    try:
        with open(filename, 'r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                rows.append({
                    "name": row["name"],
                    "score": float(row["score"]),
                    "age": int(row["age"]),
                })
    except FileNotFoundError:
        print("File not found")
    return rows


def split_dataset(rows, train_ratio=0.8):
    # prevent sluffering in original list
    shuffled = rows.copy()
    random.shuffle(shuffled)
    train_size = int(len(shuffled) * train_ratio)
    return shuffled[:train_size], shuffled[train_size:]


def save_csv(filename, rows):
    fieldnames = ["name", "score", "age"]
    try:
        with open(filename, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
    except OSError:
        print("File not found")


random.seed(42)
students = load_csv(data_file)
train_rows, test_rows = split_dataset(students)
save_csv(train_file, train_rows)
save_csv(test_file, test_rows)

print(f"Total: {len(students)}, Train: {len(train_rows)}, Test: {len(test_rows)}")
print("Train:", [row["name"] for row in train_rows])
print("Test:", [row["name"] for row in test_rows])
