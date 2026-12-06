from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []

for question in question_data:
    question_bank.append(Question(question["question"], question["correct_answer"]))

# for question in question_bank:
#     print(question.text)
#     print(question.answer)

quiz = QuizBrain(question_bank)
while quiz.still_has_question():#if quiz still has question remaining:
    quiz.next_question()

print("You've completed the quiz!")
print(f"Your final score was:  {quiz.score}/{quiz.question_number}")