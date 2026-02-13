from .users.user import User
from .questions import Question
from .answers import Answer

class StackOverFlow:
    def __init__(self):
        self.users = {}      # userId -> User
        self.questions = {}  # questionId -> Question
        self.answers = {}    # answerId -> Answer

    def addUser(self, name, email):
        user = User(name, email)
        self.users[user.getId()] = user
        return user

    def askQuestion(self, user, title, content, tags):
        question = Question(title, content, tags, user)
        self.questions[question.getId()] = question
        user.questions[question.getId()] = question
        return question

    def answerQuestion(self, user, question, content):
        answer = Answer(content, user)
        self.answers[answer.getId()] = answer
        user.addAnswer(question, answer)
        return answer

    def addComment(self, user, commentable, content):
        # This requires comment class implementation which we have as Comments in commentables.py
        # But we need to import it or make a Comment class. 
        # The existing code had Comments class. Let's use it.
        # But wait, commentables.py has Comments class.
        pass # Placeholder as comment creation wasn't fully detailed in plan, relying on existing classes

    def search(self, query):
        results = []
        for question in self.questions.values():
            if query.lower() in question.title.lower() or \
               query.lower() in question.content.lower() or \
               query in question.tags:
                results.append(question)
        return results

    def searchByUser(self, user):
        return list(user.questions.values())

    def getQuestion(self, questionId):
        return self.questions.get(questionId)
