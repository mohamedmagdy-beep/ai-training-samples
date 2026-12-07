import csv
samples = [
    "I love this product, amazing!",
    "This is terrible, very bad service",
    "It's okay, not great not bad",
]
with open("annotated_data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["text", "sentiment", "language", "notes"])
    for text in samples:
        print(f"\nText: {text}")
        sentiment = input("Sentiment (positive/negative/neutral): ")
        writer.writerow([text, sentiment, "english", ""])
print("Saved to annotated_data.csv")
