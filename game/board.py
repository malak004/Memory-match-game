from game.card import Card,CardStatus
import random
SYMBOLS = ['★', '♥', '♦', '♣', '♠', '☀', '☂', '♫', '✈', '◮', '✿', '◯']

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

if __name__ == "__main__":
    board = Board(3, 4)
    for card in board.cards:
        print(card.value, card.state.name)

        