prompts = [
    "Write a professional email to a client",
    "Explain Python to a 10 year old",
    "Summarize this article in 3 points",
]
for i, p in enumerate(prompts, 1):
    print(f"\n--- Test {i} ---")
    print(f"Prompt: {p}")
    print("Clarity: 1-5 ?")
    print("Helpfulness: 1-5 ?")
    print("Hallucination: Yes/No ?")
