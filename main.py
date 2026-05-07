class QuizEngine:
    def __init__(self):
        self.questions = []
        self.scores = {}

    def add_question(self, question, options, correct_answer):
        self.questions.append({"question": question, "options": options, "correct_answer": correct_answer})

    def start_quiz(self):
        for i, question in enumerate(self.questions):
            print(f"Question {i+1}: {question['question']}")
            for j, option in enumerate(question["options"]):
                print(f"{j+1}. {option}")
            answer = input("Enter the number of your answer: ")
            if question["options"][int(answer) - 1] == question["correct_answer"]:
                print("Correct answer!")
                self.scores[i+1] = True
            else:
                print(f"Incorrect answer. The correct answer is {question['correct_answer']}")
                self.scores[i+1] = False
        self.show_results()

    def show_results(self):
        correct_answers = sum(1 for score in self.scores.values() if score)
        total_questions = len(self.questions)
        print(f"Quiz finished! You got {correct_answers} out of {total_questions} correct.")

    def add_user(self, user_name):
        self.user_name = user_name

    def show_user_results(self):
        print(f"User {self.user_name} results:")
        for question, result in self.scores.items():
            print(f"Question {question}: {'Correct' if result else 'Incorrect'}")


quiz = QuizEngine()
quiz.add_question("What is the capital of France?", ["Paris", "London", "Berlin", "Rome"], "Paris")
quiz.add_question("What is the largest planet in our solar system?", ["Earth", "Saturn", "Jupiter", "Mars"], "Jupiter")
quiz.add_question("What is the smallest country in the world?", ["Vatican City", "Monaco", "Nauru", "Tuvalu"], "Vatican City")
quiz.add_question("What is the largest mammal?", ["Blue whale", "African elephant", "Hippopotamus", "Giraffe"], "Blue whale")
quiz.add_question("What is the largest bird?", ["Ostrich", "Emu", "Cassowary", "Kiwi"], "Ostrich")
quiz.add_user("John")
quiz.start_quiz()
quiz.show_user_results()