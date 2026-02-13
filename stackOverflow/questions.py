from uuid import uuid4
from .commentables import Commentable
from .voteTypes import VoteType, Votables
from threading import Lock
class Question(Commentable, Votables):
    def __init__(self, title, content, tags, user):
        self._id = str(uuid4())
        self.title = title
        self.content = content
        self.tags = tags
        self.user = user
        self.answers = {}
        self.comments = {}
        self.vote = 0
        self._lock = Lock()

    def getId(self):
        return self._id

    def addAnswer(self, answer):
        self.answers[answer.getId()] = answer

    def addComment(self, comment):
        self.comments[comment.getId()] = comment

    def addVote(self, vote_type):
        with self._lock:
            if vote_type == VoteType.UPVOTE:
                self.vote += 1
                self.user.reputation += 5
            elif vote_type == VoteType.DOWNVOTE:
                self.vote -= 1
                self.user.reputation -= 2
    


    