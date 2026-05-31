# Spirit of Adventure

***Text Adventure Game Engine***

A Game Engine that can load amd run text adventure games of different genres, using the same
interface and basic set of commands.

## Description

A game world is made up of rooms, connections (doors), containers, items and NPCs. The player must
use commands, like "go north", "open chest" and "take key" to collect items, explore the world and
achieve their goal(s).

## About

This is a remake of an old Text Adventure Game Engine project. The project was originally written
during my MSc course. It was originally written in C++, using text files to define the game worlds.
I am attempting to recreate and improve upon in Python, with game data stored in JSON files.

## Documentation

I have published a [full set of documentation](https://mdsimpson42.github.io/spirit-of-adventure/),
which describes how to load the engine, how to play play a game, and how to create new game worlds.
It also includes API documentation generated from Python docstrings using *MkDocs*.

## Requirements

None - The project currently does not use any non-standard Python libraries. All of the files
required to load and run the code in VSCode are included.

## Background

I originally built the engine in C++ during my MSc course. I felt that I could do a better job
now I've had a few year's software engineering experience, and by using Python and JSON, instead
of C++ and Text Files. I am also using this project to formally learn Python, so I have stuck to
all the guidelines and style rules of the language, as enforced by PyLint

## Development Progress

The project is still in its early stages. There are a number of milestones to accomplish.

- [x] - Begin process of converting code from C++ to Python
- [x] - Get a very basic first prototype of the application working
- [x] - Get the full engine with the old example game files.
- [x] - Improve the documentation of the engine and codebase.
- [ ] - Improve appearance, capitalisation etc. of input and output from the engine.
- [ ] - Optimise the engine and improve the way commands are entered into it.
- [ ] - Make defining games more user-friendly.
- [ ] - Finish implement in-progress new features, such as:
  - Vertical Connections,
  - Improved interactions,
  - Item stacks (i.e. for coins, key parts, etc.),
  - Chatty Characters.
- [ ] - Add new features, including:
  - Passwords and code-locks,
  - Progress saving,
  - Light and darkness,
  - Randomised elements,
  - [MORE COMING SOON]
- [ ] - Implement a map that shows a preview of the current room using ASCII art.

See the [GitHub Project board](https://github.com/users/mdsimpson42/projects/1) for the
latest updates on the various updates and features in development.
