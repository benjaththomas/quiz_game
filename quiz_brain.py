class QuizBrain:
    def __init__(self,q_list):
        self.q_number = 0
        self.question_list = q_list
        self.score = 0

    def still_has_questions(self):
        return self.q_number < len(self.question_list)


    def next_question(self):
        for question in self.question_list:
            self.q_number += 1
            user_answer = input(f'Q{self.q_number}. {question.text} (True/False): ')
            self.check_answer(user_answer,question.answer)


    def check_answer(self,user_answer,actual_answer):
        if user_answer.lower()==actual_answer.lower():
            self.score += 1
            print('You got it right!')
        else:
            print("That's wrong.")
        print(f'The correct answer was: {actual_answer}')
        print(f"Your current score is: {self.score}/{self.q_number}\n\n")

    def latest_score(self):
        latestscore_now = f'{self.score}/{self.q_number}'
        return latestscore_now



