from game.game import Game, MoveResult

game = Game("Malak", "easy")

while not game.is_finished():
    for i, card in enumerate(game.board.cards):
        print(i, card.value if card.state.name != "Hidden" else "?")

    result = game.select(int(input("Card number: ")))
    print(result.name)

    if result == MoveResult.MISMATCH:
        print("Second card:", game.second.value)
        input("Press Enter...")
        print("\n" * 30)
        game.hide_mismatch()

print("You won! Score:", game.score())