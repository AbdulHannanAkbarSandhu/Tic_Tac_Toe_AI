# Tic Tac Toe AI

An interactive Tic Tac Toe game with a minimax-based AI opponent. The game logic is kept separate from the Pygame interface so it can be tested without opening a graphical window.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pygame
python Game_interface.py
```

The core AI module (`AI_TicTac.py`) has no third-party runtime dependency. Run its regression tests with:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs both the tests and a Python compilation check for every pull request.

## Design

`AI_TicTac.py` owns board state, terminal-state detection, utility scoring, and minimax move selection. `Game_interface.py` is responsible for rendering and user input. The AI assumes optimal play and selects a winning move when one exists, otherwise it delays a loss.

## Features

* Human vs AI gameplay
* Minimax decision-making
* Win, loss, tie, restart, and quit states
* Visual winning line in the Pygame interface

## Requirements

* Python 3.9+
* Pygame
