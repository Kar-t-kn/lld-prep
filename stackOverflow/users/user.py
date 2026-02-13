from uuid import uuid4
from ..questions import Question

class User:
    def __init__(self,name,email):
        self._id=str(uuid4())
        self._name=name
        self._email=email
        self.questions={}
        self.answers={}
        self.comments={}
        self.reputation=0

    def getId(self):
        return self._id
    
    def askQuestion(self, title, content, tags):
        question = Question(title, content, tags, self)
        self.questions[question.getId()] = question
    
    def addAnswer(self, question, answer):
        self.answers[answer.getId()] = answer
        question.addAnswer(answer)
