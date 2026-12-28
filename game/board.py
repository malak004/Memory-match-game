from game.card import Card,CardStatus
import random
SYMBOLS=['A','G','S','E','T','L','V','Z','Q','P','H','M']

class Board:
    def __init__(self,rows,columns,symbols=SYMBOLS):
        self.rows=rows
        self.columns=columns
        self.symbols=symbols
        self.pairs=(self.columns*self.rows)//2
        self.cards=[]
        
        #creating the cards pairs by slicing the symbols to the number of pairs
        
        chosen=self.symbols[:self.pairs]*2
        for symbol in chosen:
            self.cards.append(Card(symbol))
            
        random.shuffle(self.cards)                   
    
    def get_card(self,index):
        return self.cards[index]
    
    def all_matched(self):
        for card in self.cards:
            if card.state!=CardStatus.Matched:
                return False
        return True        
        

        