import json
from pathlib import Path

rules_file = Path(__file__).parent/"H_rules.json"


def load_rules(filename):
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Can not read rules file")
        return None


def predict_grade(score, thresholds):
    for rule in thresholds:
        if score >= rule["min_score"]:
            return rule["grade"]
    return "F"


def predict_delivery_cost(distance, weight, delivery_type, delivery):
    cost = (
        delivery["base_fee"]
        + distance * delivery["distance_rate"]
        + weight * delivery["weight_rate"]
    )
    if delivery_type == "express":
        cost += delivery["express_fee"]
    return cost


def menu():
    print()
    print("1. Predict Grade")
    print("2. Predict Delivery Cost")
    print("0. Exit")


def main():
    rules = load_rules(rules_file)
    if rules is None:
        return

    while True:
        menu()
        choice = input("Enter your choice : ").strip()

        match choice:
            case "1":
                score = float(input("Enter score : "))
                grade = predict_grade(score, rules["grade_thresholds"])
                print(f"Predicted grade: {grade}")
            case "2":
                distance = float(input("Enter distance(km) : "))
                weight = float(input("Enter weight(kg) : "))
                delivery_type = input("Delivery type(standard/express) : ").strip().lower()
                cost = predict_delivery_cost(distance, weight, delivery_type, rules["delivery"])
                print(f"Predicted delivery cost: ${cost:.2f}")
            case "0":
                break
            case _:
                print("Invalid choice")


main()
