# Higher Lower Game

A command-line guessing game written in Python. Each round shows two well-known people or brands, and you guess which one has more social media followers. Every correct guess adds a point and brings in a new challenger. One wrong guess ends the game.

## How to Play

1. The game shows two accounts, **A** and **B**, each with a short description and country.
2. Type `A` or `B` to choose the one you think has more followers.
3. If you are right, your score goes up by one. Account B then becomes the new A, and a new B is picked at random.
4. If you are wrong, the game ends and shows your final score.

Try to get the longest streak you can.

## Requirements

- Python 3.6 or newer
- No external packages are needed

## How to Run

Clone the repository and start the game:

```bash
git clone https://github.com/aboodhasanain/Higher_Lower_Game.git
cd Higher_Lower_Game
python main.py
```

On some systems you may need to use `python3` instead of `python`.

## Project Structure

| File | Description |
|---|---|
| `main.py` | The game logic: picks the accounts, checks your answer and keeps score |
| `game_data.py` | The list of 50 accounts with their name, follower count (in millions), description and country |
| `art.py` | The ASCII art for the game logo and the "VS" sign |

## What I Practised

- Lists and dictionaries
- Functions and `return` values
- `while` loops and `if` / `elif` / `else` statements
- Importing my own modules
- Random selection with the `random` module
