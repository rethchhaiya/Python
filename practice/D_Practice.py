# to use csv file
import csv
from pathlib import Path

data_file = Path(__file__).parent/"D_students.csv"


def load_csv(filename):
    rows = []
    try:
        with open(filename, 'r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                rows.append({
                    # convert to a correct data type    
                    "name": row["name"],
                    "score": float(row["score"]),
                    "age": int(row["age"]),
                })
                # print(rows) 
    except FileNotFoundError:
        print("File not found")
    return rows


def average(values):
    return sum(values) / len(values)


def column_stats(rows, column):
    values = [row[column] for row in rows]
    return {
        "average": round(average(values), 2),
        "max": max(values),
        "min": min(values),
    }


students = load_csv(data_file)

if students:
    print(f"Loaded {len(students)} students")
    for column in ("score", "age"):
        stats = column_stats(students, column)
        print(f"{column}: average={stats['average']}, max={stats['max']}, min={stats['min']}")
