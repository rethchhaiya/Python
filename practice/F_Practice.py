import re

spam_messages = [
    "Win a free prize now! Claim your cash bonus today!",
    "Congratulations winner! You won a free ticket. Claim your prize now!",
    "Get rich quick! Earn cash fast with this free offer. Act now!",
]

test_messages = [
    "Claim your free prize now!",
    "Can we meet tomorrow to review the project?",
    "Earn cash fast with this free offer!",
]


def word_counts(text):
    counts = {}
    for word in re.findall(r"[a-z]+", text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return counts


def find_spam_words(messages):
    spam_counts = {}
    for message in messages:
        for word, count in word_counts(message).items():
            spam_counts[word] = spam_counts.get(word, 0) + count
    return sorted(
        (word for word, count in spam_counts.items() if count >= 2 and len(word) > 2),
        key=lambda word: (-spam_counts[word], word),
    )


def flag_spam(text, spam_words, threshold=2):
    counts = word_counts(text)
    matched = [word for word in spam_words if word in counts]
    return matched, len(matched) >= threshold


spam_words = find_spam_words(spam_messages)
print("High-frequency spam words:", spam_words)
print()

for message in test_messages:
    matched, is_spam = flag_spam(message, spam_words)
    print(f"Message: {message}")
    print(f"Counts: {word_counts(message)}")
    print(f"Spam words matched: {matched}")
    print("Result:", "SPAM" if is_spam else "HAM")
    print()
