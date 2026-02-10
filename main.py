from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []
# print(question_data)
for item in question_data:
    object_question = item['text']
    object_answer = item['answer']
    new_question = Question(object_question,object_answer)
    question_bank.append(new_question)

quiz = QuizBrain(question_bank)
while quiz.still_has_questions():
    quiz.next_question()

latest_score = quiz.latest_score()

print("\nYou've completed the quiz.")
print(f'Your final score is: {latest_score}')