# Spirit of Adventure

***Text Adventure Game Engine***

A remake of an old Text Adventure Game Engine project in Python. The aim was not to just create a
single text adventure game, but to create a Game Engine that could load multiple different games
specified in JSON (formerly text) files. This way, new games can be created/downloaded and played
in the engine, using the same interface and set of basic commands.

## Description

A game world is made up of rooms, connections(doors), containers, items and NPCs. The player must
use commands, like "go north", "open chest" and "take key" to collect items, explore the world and
achieve their goal(s).

## Requirements

None - The project currently does not use any non-standard Python libraries. All of the files
required to load and run the code in VSCode are included.

## Documentation

API documentation is generated from Python docstrings using MkDocs and mkdocstrings.

To build docs locally:

```bash
pip install -r requirements-docs.txt
mkdocs serve
```

The docs site uses markdown files in the `documentation` folder. Generated static files are
written to the `docs` folder.

On pushes to `main` that include Python or docs changes, GitHub Actions runs
`.github/workflows/docs.yml` to build and deploy the docs to GitHub Pages.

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
