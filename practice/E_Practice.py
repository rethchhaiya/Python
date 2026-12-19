scores = [78, 92, 45, 88, 60, 33, 95, 71, 50, 84, 88, 92, 78, 60, 88]


def mean(scores):
    return sum(scores) / len(scores)


def median(scores):
    ordered = sorted(scores)
    n = len(ordered)
    middle = n // 2
    if n % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def mode(scores):
    counts = {}
    for score in scores:
        counts[score] = counts.get(score, 0) + 1
    highest = max(counts.values())
    return sorted(score for score, count in counts.items() if count == highest)


def variance(scores):
    avg = mean(scores)
    return sum((score - avg) ** 2 for score in scores) / len(scores)


def standard_deviation(scores):
    return variance(scores) ** 0.5


print(f"Mean: {mean(scores):.2f}")
print(f"Median: {median(scores)}")
print(f"Mode: {mode(scores)}")
print(f"Variance: {variance(scores):.2f}")
print(f"Standard deviation: {standard_deviation(scores):.2f}")
