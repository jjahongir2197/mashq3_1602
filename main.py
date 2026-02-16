import time

class Question:
    def __init__(self, text, answer):
        self.text = text
        self.answer = answer

class Quiz:
    def __init__(self):
        self.questions = []
        self.score = 0

    def add(self, q):
        self.questions.append(q)

    def start(self):
        for q in self.questions:
            print(q.text)
            a = input("Javob: ")
            if a.lower() == q.answer.lower():
                self.score += 1

        print("Natija:", self.score, "/", len(self.questions))

quiz = Quiz()
quiz.add(Question("2+2?", "4"))
quiz.add(Question("Python kim yaratgan?", "Guido"))

quiz.start()
