class QuizBrain:
    def __init__(self, q_list):
        self.question_number = 0
        self.question_list = q_list
        self.score = 0

    def still_has_question(self):
        return self.question_number < len(self.question_list)

    def check_answer(self, user_answer, correct_answer):
        if user_answer.lower() == correct_answer.lower():
            print('You got it right!')
            self.score += 1
        else:
            print("That's incorrect")
            print(f"The right answer is {correct_answer}")
        print(f'Your current score is:{self.score}/{self.question_number}\n')

    def next_question(self):
        question = self.question_list[self.question_number]
        self.question_number += 1
        choice = input(f'Q{self.question_number}:{question.text} (True/False)?:')
        self.check_answer(choice, question.answer)

