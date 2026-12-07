def check_response(question, answer, facts):
    print(f"Q: {question}")
    print(f"AI Answer: {answer}")
    print(f"True Facts: {facts}")
    score = input("Is answer correct? (yes/no/partial): ")
    with open("evaluation_log.txt", "a", encoding="utf-8") as f:
        f.write(f"Q: {question} | Answer: {answer} | Verdict: {score}\n")
    print("Logged!")

check_response(
    "What is capital of Egypt?",
    "Cairo",
    "Cairo is capital of Egypt"
)
