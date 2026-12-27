from board import Board
from card import CardStatus
from enum import Enum

levels={'easy':(3,4),
        'medium':(4,4),
        'hard':(4,6)
        }

class MoveResult(Enum):
    FIRST='FIRST'
    MATCH='MATCH '
    MISMATCH ='MISMATCH'
    IGNORE='IGNORE'

class Game:
    def __init__(self,name,level):
        self.name=name
        self.level=levels[level.lower()]
        rows,cols=self.level
        self.board=Board(rows,cols)
        self.first=None
        self.second=None
        self.attempts=0
        self.matched_pairs=0
        
    def select(self,index):
        if self.second!=None:
            return MoveResult.IGNORE
        
        card=self.board.cards[index]
        
        if  card.reveal():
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
                    return MoveResult.MATCH
                else:
                    return MoveResult.MISMATCH
        else:
            return MoveResult.IGNORE
    
    def hide_mismatch(self):
        if self.second==None:
            return 'nothing to hide'
        else:
            self.first.hide()
            self.second.hide()
            self.first=None
            self.second=None
            
    def is_finished(self):
        for i in self.board.cards:
            if i.state!= CardStatus.Matched:
                return False
        return True
                
        
if __name__ == "__main__":
    game = Game("Malak", "easy")
    print([c.value for c in game.board.cards])
    print(game.select(0))
    print(game.select(0))   
    print(game.select(1))              
            
                
        