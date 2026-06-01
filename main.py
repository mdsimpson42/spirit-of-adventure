""" Spirit of Adventure - Point of entry for the application. """

import sys

from source.game.game_engine import GameEngine


def main() -> None:
    """ Initialise and run the game engine. """

    if len(sys.argv) > 1:
        print('Argument List:', str(sys.argv))
        filename = sys.argv[1]
    else:
        filename = None

    game_engine = GameEngine()
    game_engine.run(filename)


if __name__ == "__main__":
    main()
