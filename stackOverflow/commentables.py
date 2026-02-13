from abc import ABC,abstractmethod
from uuid import uuid4

class Commentable(ABC):
    @abstractmethod
    def addComment(self,comment):
        pass


class Comments(Commentable):
    def __init__(self,content):
        self._id=str(uuid4())
        self.content=content
        self.comments={}

    def getId(self):
        return self._id

    def addComment(self, comment: 'Comments'):
        self.comments[comment.getId()]=comment
