import random

class FruitQuiz:
    def __init__(self):
        self.questions = {"What fruit is known as the 'king of fruits'?": "Durian",
                          "Which fruit is the main ingredient in guacamole?": "Avocado", 
                            "What fruit has seeds on the outside?": "Strawberry",
                            "Which fruit is used to make wine?": "Grape",
                            "What fruit is the largest in the world?": "Watermelon"}
        

    def start_quiz(self):
        while True:
            question, answer = random.choice(list(self.questions.items()))
            user_answer = input(question + " ")
            if user_answer.strip().lower() == answer.lower():
                print("Correct!")
            else:
                print(f"Wrong! The correct answer is {answer}.")
            
            play_again = input("Do you want to play again? (yes/no): ")
            if play_again.lower() != "yes":
                break

quiz = FruitQuiz()
quiz.start_quiz()
print("Thanks for playing! But you will find this quiz addicting, so you might want to play again!")
    