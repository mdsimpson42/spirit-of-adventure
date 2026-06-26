<p align="center">
    <img width="727" height="342" alt="image" style="align-center" src="https://github.com/user-attachments/assets/ca45924c-8c40-43f9-a7cc-f26286064908" />
</p>

# Spirit of Adventure

***Text Adventure Game Engine***

A Game Engine that can load and run text adventure games of different genres,
using the same interface and basic set of commands.

- [Full documentation for the game and code](https://mdsimpson42.github.io/spirit-of-adventure/).

## Description

A game world is made up of rooms, connections(doors), containers, items, and
NPCs. The player must use commands, like "go north", "open chest" and
"take key" to collect items, explore the world and achieve their goal(s).

<p align="center">
    <img width="940" height="562" alt="image" src="https://github.com/user-attachments/assets/1a2038ba-cd05-4f6d-ac26-f28807e6be2f" />
</p>

## Requirements

The following Python packages are required to compile and run the game engine:

### pyfiglet

The `[pyfiglet](https://pypi.org/project/pyfiglet/)` package is required to display some
in-game text using ASCII art. You can install it using pip:

`pip install pyfiglet`

## Background

I originally built the engine in C++ during my MSc course. I felt that I could
do a better job now that I've had a few years of software engineering experience,
and by using Python and JSON, instead of C++ and Text Files. I am also using this
project to formally learn Python, so I have stuck to all the guidelines and
style rules of the language, as enforced by PyLint

## More

A full list of features, commands etc. will be available on the wiki, once the
original features of the C++ game have been reimplemented and the repository
goes public.

## Defining a Game World

Game worlds are defined in JSON files, stored in the 'games' folder. The
'docs' folder contains
[documentation on how to define a game world](docs/defining-the-game-world.md),
as well as a [template world](docs/template-world.json) that can be used as a
starting point for defining new game worlds. Several example game world files
are included in the 'games' folder.

## Creating the Executable

To create an executable version of the game, which does not require Python or any
dependencies to be installed to run, you can use PyInstaller.

```bash
pip install -U pyinstaller
pyinstaller --clean --noconfirm main.spec
```

## Development Progress

The project is still in its early stages. There are a number of milestones to
accomplish.

- [x] - Begin process of converting code from C++ to Python
- [x] - Get a very basic first prototype of the application working
- [x] - Get the full engine with the old example game files.
- [x] - Improve the documentation of the engine and codebase.
- [ ] - Improve appearance, capitalisation etc. of output text.
- [ ] - Optimise the engine and improve the way commands are entered into it.
- [ ] - Make defining games more user-friendly.
- [ ] - Finish implementing in-progress new features, such as:
  - Vertical
    Connections,
  - Improved interactions,
  - Item stacks (i.e. for coins, key parts, etc.),
  - Chatty Characters.
- [ ] - Add new features, including:
  - Passwords and code locks,
  - Progress saving,
  - Light and darkness,
  - Randomised elements,
  - [MORE COMING SOON]
- [ ] - Implement a map that shows the game world and/or the current room
    using ASCII art.

See the [GitHub Project board](https://github.com/users/mdsimpson42/projects/1)
for the latest updates on the various updates and features in development.

## Licensing

This project has separate licenses for source code and game content, as described below:

- The source code in this repository is licensed under the
[MIT License](LICENSE).
- Game content (world definitions and related text content) is licensed under the
[Creative Commons Attribution 4.0 International License](LICENSE-CC-BY-4.0) (CC BY 4.0).

In this repository, CC BY 4.0 applies to:

- Game World files in `games/`
