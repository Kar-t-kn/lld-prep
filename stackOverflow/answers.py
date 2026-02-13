from .commentables import Commentable
from uuid import uuid4
from threading import Lock
from .voteTypes import VoteType, Votables

class Answer(Commentable, Votables):
    def __init__(self, content, user):
        self._id = str(uuid4())
        self.content = content
        self.user = user
        self.comments = {}
        self.vote = 0
        self._lock = Lock()

    def getId(self):
        return self._id

    def addComment(self, comment):
        self.comments[comment.getId()] = comment

    def addVote(self, voteType):
        with self._lock:
            if voteType == VoteType.UPVOTE:
                self.vote += 1
                self.user.reputation += 10
            elif voteType == VoteType.DOWNVOTE:
                self.vote -= 1
                self.user.reputation -= 2