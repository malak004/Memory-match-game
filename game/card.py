from enum import Enum

class CardStatus(Enum):
    Hidden='HIDDEN'
    Revealed='REVEALED'
    Matched='MATCHED'
    


class Card:
    def __init__(self,value):
        self.value=value
        self._state=CardStatus.Hidden
        
    def reveal(self):
        if self._state!=CardStatus.Hidden: #the card must be hidden to be revealed
            return False
        self._state=CardStatus.Revealed
        return True
    
    def match(self):
        if self._state!=CardStatus.Revealed:  #the card must be reaveled to match
            return False
        self._state=CardStatus.Matched
        return True
    
    def hide(self):
        if self._state!=CardStatus.Revealed: #if card matche can't hide it
            return False
        else:
            self._state=CardStatus.Hidden
        return True
            
    @property
    def state(self):
        return self._state
    
