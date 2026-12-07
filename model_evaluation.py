# Simple accuracy evaluation
true_labels = ["cat", "dog", "cat", "dog", "cat"]
predicted = ["cat", "dog", "dog", "dog", "cat"]

correct = sum(1 for t, p in zip(true_labels, predicted) if t == p)
accuracy = correct / len(true_labels) * 100

print(f"Total: {len(true_labels)}")
print(f"Correct: {correct}")
print(f"Accuracy: {accuracy}%")
if accuracy >= 80:
    print("Result: PASS - Good Model")
else:
    print("Result: FAIL - Needs Retraining")
