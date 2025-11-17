import random

def run_quiz():
    questions = [
        {
            "question": "What is the capital of Bangladesh?",
            "options": ["A. Chittagong", "B. Dhaka", "C. Khulna", "D. Barishal"],
            "answer": "B"
        },
        {
            "question": "Which river is the longest in Bangladesh?",
            "options": ["A. Jamuna", "B. Padma", "C. Meghna", "D. Brahmaputra"],
            "answer": "D"
        },
        {
            "question": "Who is the Father of the Nation of Bangladesh?",
            "options": ["A. Ziaur Rahman", "B. Tajuddin Ahmed", "C. Sheikh Mujibur Rahman", "D. Sher-e-Bangla"],
            "answer": "C"
        },
        {
            "question": "What is the national flower of Bangladesh?",
            "options": ["A. Rose", "B. Lotus", "C. Water Lily (Shapla)", "D. Sunflower"],
            "answer": "C"
        },
        {
            "question": "How many districts are there in Bangladesh?",
            "options": ["A. 64", "B. 62", "C. 60", "D. 68"],
            "answer": "A"
        },
        {
            "question": "What is the result of 12 * 8?",
            "options": ["A. 60", "B. 72", "C. 84", "D. 96"],
            "answer": "D"
        },
        {
            "question": "Which is the largest sea beach in the world?",
            "options": ["A. Kuakata", "B. Cox's Bazar", "C. Patenga", "D. St. Martin"],
            "answer": "B"
        },
        {
            "question": "Which is the national animal of Bangladesh?",
            "options": ["A. Royal Bengal Tiger", "B. Elephant", "C. Deer", "D. Cow"],
            "answer": "A"
        },
        {
            "question": "What is the chemical symbol of water?",
            "options": ["A. CO2", "B. O2", "C. H2O", "D. HO2"],
            "answer": "C"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["A. Earth", "B. Mars", "C. Venus", "D. Jupiter"],
            "answer": "B"
        },
        {
            "question": "How many continents are there?",
            "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
            "answer": "C"
        },
        {
            "question": "Which gas do plants release during photosynthesis?",
            "options": ["A. Oxygen", "B. Carbon dioxide", "C. Hydrogen", "D. Nitrogen"],
            "answer": "A"
        },
        {
            "question": "What is 50 / 5?",
            "options": ["A. 5", "B. 10", "C. 15", "D. 25"],
            "answer": "B"
        },
        {
            "question": "Which country invented the computer (concept)?",
            "options": ["A. Germany", "B. USA", "C. UK", "D. Japan"],
            "answer": "C"
        },
        {
            "question": "What color is the sun when seen from space?",
            "options": ["A. Yellow", "B. White", "C. Red", "D. Orange"],
            "answer": "B"
        }
    ]

    print("\nWelcome to the 15-Question Quiz!\n")

    while True:
        score = 0
        random.shuffle(questions)

        print("Please type A, B, C, or D for each answer.\n")

        for i, q in enumerate(questions, start=1):
            print(f"Q{i}: {q['question']}")
            for opt in q["options"]:
                print(opt)

            while True:
                answer = input("Your answer (A/B/C/D): ").strip().upper()
                if answer in ("A", "B", "C", "D"):
                    break
                print("Invalid input. Please type A, B, C, or D.")

            if answer == q["answer"]:
                print("Correct!\n")
                score += 1
            else:
                print(f"Wrong. The correct answer was {q['answer']}.\n")

        print(f"Quiz finished! You scored {score} out of {len(questions)}.\n")

        again = input("Play again? (yes/no): ").strip().lower()
        if again != "yes":
            print("Thanks for playing. Goodbye!")
            break

if __name__ == "__main__":
    run_quiz()
