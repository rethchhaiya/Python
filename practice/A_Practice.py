
def average(scores):
    total_score = 0
    for i in scores:
        total_score += i
    average = total_score / len(scores)
    return average

def highest_score(scores):
    max = scores[0]
    # min = scores
    for score in scores: 
        if max < score:  # noqa: PLR1730
            max = score
    return max

scores = [78, 92, 45, 88, 60, 33, 95, 71, 50, 84]

print(f"Student Average: {average(scores)}")
print(f"Student highest score: {highest_score(scores)}")