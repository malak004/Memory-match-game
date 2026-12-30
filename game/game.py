from game.board import Board
from enum import Enum
from game.scoring import scoring
import time
levels={'easy':(3,4),
        'medium':(4,4),
        'hard':(4,6)
        }

class MoveResult(Enum):
    FIRST='FIRST'
    MATCH='MATCH'
    MISMATCH ='MISMATCH'
    IGNORE='IGNORE'

class Game:
    def __init__(self,name,level):
        self.name=name.strip()
        if not self.name:
            raise ValueError ('Name cannot be empty')
        
        if not self.name.isalpha():
            raise ValueError ('Name must be in letters only')
        
        self.level=level.lower()
        rows,cols=levels[self.level]
        self.board=Board(rows,cols)
        self.first=None
        self.second=None
        self.attempts=0
        self.matched_pairs=0
        self.start_time=None
        self.end_time=None
        
    def select(self,index):
        if self.second!=None:  # to make sure that nothing will happen until the second card is hidden or matched
            return MoveResult.IGNORE
        
        card=self.board.cards[index]
        
        if card.reveal():
            if self.start_time==None:
                self.start_time=time.monotonic()
            if self.first==None:
                self.first=card
                return MoveResult.FIRST
            
            elif self.second==None:
                self.attempts+=1
                self.second=card
                
                if self.first.value==self.second.value:
                    self.first.match()
                    self.second.match()
                    self.first=None
                    self.second=None
                    self.matched_pairs+=1
                    
                    if self.is_finished():              
                        self.end_time=time.monotonic()  
                    return MoveResult.MATCH
                
                else:
                    return MoveResult.MISMATCH
        
        else:
            return MoveResult.IGNORE
    
    def hide_mismatch(self):
        
        if self.second==None:
            return ''
        
        else:
            self.first.hide()
            self.second.hide()
            self.first=None
            self.second=None
            
    def is_finished(self):
        return self.board.all_matched()
   
    def elapsed_time(self):

        if self.start_time is None:
            return 0

        if self.end_time is not None:
            return self.end_time - self.start_time

        return time.monotonic() - self.start_time
    
    def score(self):
        return scoring(self.attempts, self.matched_pairs, self.elapsed_time(),
                    self.board.pairs, self.level)
    
    def result(self):
        return {"name": self.name, "level": 
            self.level, "score": self.score(), 
            "time": int(self.elapsed_time()), "attempts": self.attempts}
                    
        