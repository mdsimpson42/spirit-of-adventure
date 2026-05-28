# Getting Started

This guide shows how to run the game engine and load a game.

## Run the engine

From the project root, run:

```bash
python main.py
```

When the engine starts, it asks you to choose an adventure.

## Select a Game

At the prompt, you can:

- Type `games` to list all available game files.
- Select a game by either:
  - Entering a game number (ID) from that list.
  - Entering the game name.
- Type `quit` to exit.

### Example flow

```text
::> Choose your adventure: games

1 - Crypts and Creatures [Fantasy]
2 - The Manor House [Mystery]
3 - Queen and Country [Spy Thriller]

::> Choose your adventure: 1
```

## Optional: launch directly into a game

You can pass a game filename as a command-line argument:

```bash
python main.py "crypts and creatures.json"
```

If a filename is passed, the engine attempts to load that game directly.
