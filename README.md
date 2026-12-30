# Memory Match Game

A single-player card-matching game written in Python with a Tkinter GUI.
Find all matching pairs with as few attempts and as little time as possible.

ITI, AI & Machine Learning Track: Python Programming Final Project.

## Features

- Three difficulty levels

  | Level | Board | Pairs |
  |---|---|---|
  | Easy | 3 x 4 | 6 |
  | Medium | 4 x 4 | 8 |
  | Hard | 4 x 6 | 12 |

- Player name validation (empty names are rejected)
- Live time, attempts, matched pairs, remaining pairs and score
- Timer starts on the first card click and stops when the game ends
- Mismatched cards hide after one second; other clicks are ignored meanwhile
- Restart and return to the main menu at any time
- Results saved to JSON, with a leaderboard for each difficulty

## Requirements

- Python 3.10 or later
- Tkinter (included in the standard Windows installer of Python)
- No third-party packages

## Installation

```bash
git clone https://github.com/USERNAME/REPO.git
cd REPO
```

## Running

Run all commands from the project root folder.

| Command | What it does |
|---|---|
| `python main.py` | Starts the game with the GUI |
| `python play.py` | Plays in the terminal, without the GUI |
| `python -m tests.tests` | Runs the game logic checks |

## Project Structure

```
main.py              GUI entry point
play.py              terminal version
game/
  card.py            Card and CardStatus
  board.py           creates and shuffles the cards
  game.py            game rules, state and timer
  scoring.py         score formula
storage/
  leaderboard.py     save, load and rank results
gui/
  app.py             Tkinter screens
tests/
  tests.py           checks for the game logic
```

The `game` package does not import Tkinter, so the game logic runs without
the GUI. The GUI calls `Game`, and only `storage` reads or writes the file.

## Scoring

While playing:

```
score = max(0, matched_pairs x points_per_pair - mismatches x 10)
```

When all pairs are matched, a time bonus is added once:

```
bonus = max(0, total_pairs x seconds_per_pair - seconds)
```

| Level | Points per pair | Seconds per pair |
|---|---|---|
| Easy | 100 | 30 |
| Medium | 150 | 40 |
| Hard | 200 | 50 |

The score goes up with each pair and down only with mistakes. It does not drop
while the player is thinking. Speed is rewarded at the end, and the score is
never negative.

Examples (Medium, finished game):

| Mismatches | Time | Before bonus | Bonus | Final score |
|---|---|---|---|---|
| 4 | 105 s | 1160 | 215 | 1375 |
| 12 | 180 s | 1080 | 140 | 1220 |

## Leaderboard

Results are stored in `results.json`. Each level is ranked by:

1. Higher score
2. Faster time
3. Fewer attempts

Only completed games are saved. A missing or damaged file is treated as an
empty leaderboard. Saving after that replaces the damaged file.

## Design Decisions

### Card state representation

| Option | Trade-off |
|---|---|
| Two booleans (`is_revealed`, `is_matched`) | Simple, but allows unclear combinations |
| `Enum` (`Hidden`, `Revealed`, `Matched`) | A card is always in exactly one state |

**Chosen: Enum.** A misspelled member raises an error, while a misspelled
string would fail silently.

### How the GUI learns of changes

| Option | Trade-off |
|---|---|
| Observer: the game notifies the GUI | Flexible, but needs registration and callbacks |
| Return value: the GUI calls the game, then redraws | Simple and easy to follow |

**Chosen: return value.** `Game.select()` returns `FIRST`, `MATCH`,
`MISMATCH` or `IGNORE`, and there is only one GUI to update.

### How to verify random shuffling

| Option | Trade-off |
|---|---|
| Seeded random generator | Repeatable, but `Board` must accept the generator |
| Inspect boards from several games | Needs no extra code, but is a manual check |

**Chosen: inspection.** Print the card values of several new boards and check
that the order changes and each symbol appears exactly twice.


## AI Use

AI assistance was used in this project. See [AI_LOG.md](AI_LOG.md).