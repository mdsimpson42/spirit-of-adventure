# Spirit of Adventure

***Text Adventure Game Engine***

A Game Engine that can load amd run text adventure games of different genres, using the same
interface and basic set of commands.

## About

This is a remake of an old Text Adventure Game Engine project. The project was originally written
during my MSc course. It was originally written in C++, using text files to define the game worlds.
I am attempting to recreate and improve upon in Python, with game data stored in JSON files.

## Description

A game world is made up of rooms, connections (doors), containers, items and NPCs. The player must
use commands, like "go north", "open chest" and "take key" to collect items, explore the world and
achieve their goal(s).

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

## More

A full list of features, commands etc. will be available on the wiki, once the original features
of the C++ game have been reimplemented and the repository goes public.

## Defining a Game World

Game worlds are defined in JSON files, stored in the 'games' folder. The 'docs' folder contains
[documentation on how to define a game world](docs/defining-the-game-world.md), as well as a
[template world](docs/template-world.json) that can be used as a starting point for defining
new game worlds. Several example game world files are included in the 'games' folder.

## Development Progress

The project is still in its early stages. There are a number of milestones to accomplish.

- [x] - Begin process of converting code from C++ to Python
- [x] - Get a very basic first prototype of the application working
- [x] - Get the full engine with the old example game files.
- [ ] - Improve appearance, capitalisation etc. of input and output from the engine.
- [ ] - Optimise the engine and improve the way commands are entered into it.
- [ ] - Make defining games more user-friendly.
- [ ] - Finish implement in-progress new features, such as Vertical Connections, Chatty Characters.
- [ ] - Add new features, including: [COMING SOON]
- [ ] - Implement a map that shows a preview of the current room using ASCII art.
