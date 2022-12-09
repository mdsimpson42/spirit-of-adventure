""" Test """

import sys

from source.game.game_engine import GameEngine

def main():
    """ Test """

    if len(sys.argv) > 1:
        print ('Argument List:', str(sys.argv))
        filename = sys.argv[1]
    else:
        filename = None

    game_engine = GameEngine()
    game_engine.run(filename)

if __name__ == "__main__":
    main()
