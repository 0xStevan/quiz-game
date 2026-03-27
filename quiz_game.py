import random
questions = [
    {
    "question": "What is the capital of France?",
    "options": ["A. London", "B. Paris", "C. Rome", "D. Berlin"],
    "answer": "B"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["A. Central Processing Unit", "B. Computer Personal Unit", "C. Central Program Utility", "D. Core Processing Unit"],
        "answer": "A"
    },
    {
        "question": "What is 12 x 12?",
        "options": ["A. 124", "B. 140", "C. 144", "D. 148"],
        "answer": "C"
    },
    {
        "question": "Which language is used for web styling?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. Java"],
        "answer": "C"
    },
    {
        "question": "What symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. --", "D. /*"],
        "answer": "B"
    }
]

def run_quiz():
    random.shuffle(questions)
    score = 0

    for q in questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)
        answer = input("Your answer (A/B/C/D): ").upper()
        if answer == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The answer was {q['answer']}")

    print(f"\nYou scored {score}/{len(questions)}")

if __name__ == "__main__":
    run_quiz()