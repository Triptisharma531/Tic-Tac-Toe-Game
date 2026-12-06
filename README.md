# ❌⭕ Tic Tac Toe Game

A command-line **Tic Tac Toe** game written in pure Python (no external dependencies to play).
Play against a friend or challenge the computer — the **hard** mode uses the
**Minimax algorithm with alpha-beta pruning**, so it can never be beaten.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## ✨ Features

- 👥 Player vs Player mode
- 🤖 Player vs Computer mode with two difficulty levels
  - **Easy** – random moves
  - **Hard** – unbeatable Minimax AI
- 🔁 Play again with a running scoreboard (players swap who goes first)
- ✅ Input validation (invalid or occupied cells are rejected)
- 🧪 Unit tests with `pytest` and a GitHub Actions CI workflow

## 📁 Project Structure

```
tic-tac-toe-game/
├── tic_tac_toe/
│   ├── __init__.py      # package exports
│   ├── __main__.py      # enables `python -m tic_tac_toe`
│   ├── ai.py            # Minimax AI + random move
│   ├── board.py         # board state & win detection
│   ├── cli.py           # menus, scoreboard, play-again loop
│   ├── game.py          # single-game loop
│   └── players.py       # HumanPlayer & ComputerPlayer
├── tests/
│   ├── test_ai.py
│   ├── test_board.py
│   └── test_game.py
├── .github/workflows/tests.yml
├── main.py              # entry point
├── pyproject.toml
├── requirements.txt
├── LICENSE
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### Requirements
- Python 3.8 or newer

### Run the game

```bash
git clone https://github.com/<Triptisharma531>/tic-tac-toe-game.git
cd tic-tac-toe-game
python main.py
```

Alternatively: `python -m tic_tac_toe`

Or install it as a command:

```bash
pip install .
tictactoe
```

## 🎮 How to Play

Cells are numbered 1–9 like a phone keypad (top-left = 1, bottom-right = 9):

```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

Enter the number of the cell where you want to place your mark. Get three in a
row (horizontal, vertical or diagonal) to win!

## 🧪 Running Tests

```bash
pip install -r requirements.txt
pytest -v
```

## 🧠 How the AI Works

The computer evaluates every possible future game using **Minimax**: it assumes
you play perfectly and picks the move that maximises its own outcome. Wins found
sooner score higher and losses are delayed as long as possible. **Alpha-beta
pruning** skips branches that cannot affect the result, keeping it instant.

## 🛠️ Upload to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Tic Tac Toe game"
git branch -M main
git remote add origin https://github.com/<your-username>/tic-tac-toe-game.git
git push -u origin main
```

## 🤝 Contributing

Pull requests are welcome! Ideas: a Tkinter/Pygame GUI, larger boards, online play.

## 📄 License

Released under the [MIT License](LICENSE).
