from data import question_data

class Question:
    def __init__(self,text,answer):
        self.text = text
        self.answer = answer



if __name__ == "__main__":
    new_q = Question("Which is the tallest building?","Burj Khalifa")
    print(new_q.text, new_q.answer)
    print(question_data)