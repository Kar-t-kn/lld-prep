from enum import Enum
from abc import ABC, abstractmethod

class VoteType(Enum):
    UPVOTE=1
    DOWNVOTE=-1

class Votables(ABC):
    @abstractmethod
    def addVote(self,voteType: VoteType):
        pass