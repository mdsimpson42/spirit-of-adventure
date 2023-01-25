# Defining a Game World

This document describes how to define a game world for the Spirit of Adventure engine.   

There is also Here's an example [template world](template-world.json), or you can look at the [existing game files](../games/).

## The Game World

The JSON in each game file defines the world in which the game takes place.  
  
The Game World has a number of properties:

- **Title**: The Name of the Game.
- **Description**: A description of the game, shown when the player enters the game world.

The rest of the objects in the game world are then defined. These are:
  
- [**Locations**](#locations): The Rooms/Locations that make up the Game world.
- [**Connections**](#connections): The Doors/Connections between Locations.
- [**Items**](#items): Items that the player use or pick up.
- [**Characters**](#characters): Characters the player can interact with.
- [**Containers**](#containers): Items containing other items.
- [**Goals**](#goals): The things that the player must accomplish to make progress through the game.

These are described in more detail below:

## Locations

Each location/room is a contained space which the player can interact with. It can contain doors/connections, as well as items and characters.

Each location has the following properties:

- **ID (int)**: a unique identifier for that room.
- **Name (string)**: the name of the room.
- **Description (string)**: a more detailed description of the room.

## Connections

A connection represents a door or other connection between two rooms/locations.  
A connection has the following properties:

- **ID (int)**: a unique identifier for the item.
- **Name (string)**: the name of the item.
- **Description (string)**: a more detailed description of the item.
- **Room 1 (int)**: the ID of the previous room/connection.
- **Room 2 (int)**: the ID of the next room/connection.
- **Direction (string)**: the direction of travel through that connection.

i.e. if Room 1 = 5, Room 2 = 7 and Direction = "north", then the connection will be to the north of room 5 and to the south of room 7, and will connect the two rooms.

A door is a special type of connection, which has the following properties:

- **Locked (boolean)**: a flag describing whether the room is locked and requires a key to open it (assumed 'False' if not specified).
- **Key ID (int)**: the ID of the object required to open the door.

*Note: it is possible to have a door that is locked, but with no key ID, meaning that it is a door that is impossible to open (but players may not like this!).*

## Items

An item is any object in the game that a player can interact with.

An item has the following properties:

- **ID (int)**: a unique identifier for the item.
- **Name (string)**: the name of the item.
- **Description (string)**: a more detailed description of the item.

An item may optionally have the following properties:

- **Moveable (boolean)**: a flag describing whether the object can be picked up by the player (assumed 'True' if not specified).

## Characters

A character is an entity that can be interacted with. They might just reply to the player with dialogue, or may give an item(s) as a reward.

A character has the following properties:

- **ID (int)**: a unique identifier for the item.
- **Name (string)**: the name of the item.
- **Description (string)**: a more detailed description of the item.
- **Phrase One (string)**: a phrase which is spoken to the player when they talk to the character.

A character may also have the following properties:

- **Required Item (int)**: the ID of an item that the player must give to the character to earn a reward.
- **Reward (List of Items)**: the item(s) given to the player as a reward for giving the character the required item.
- **Phrase Two (string)**: a phrase spoken when the player talks to the character while carrying the required item.
- **Phrase Three (string)**: a phrase spoken when the player talks to the character after receiving their reward item.

## Containers

A container is an item that contains other items, such as a chest or cupboard. A container may be locked and will need to be opened to see what is inside. Containers are not moveable.

- **ID (int)**: a unique identifier for the container.
- **Name (string)**: the name of the container.
- **Description (string)**: a more detailed description of the container.
- **Contents (List of Items)**: the items contained in the container, which can be retrieved once the container is opened.

A container may optionally have:

- **Locked (boolean)**: is the container locked.
- **Key ID (id)**: the ID of an item that is used to unlock the container.

## Goals

Goals are tasks for the player to complete, such as picking up a certain item or entering a specific room. These give the player a sense of progress through the story. Goals can also end the game in either victory or defeat.

- **ID (int)**: a unique identifier for the goal.
- **Name (string)**: the name of the goal.
- **Description (string)**: a more detailed description of the goal.
- **Completed Text (string)**: the text displayed to the player when the goal is complete.

Either:

- **Required Item ID (int)**: the ID of an item the player must acquire to complete the goal.

Or:

- **Required Room ID (int)**: the ID of a room that the player must enter to complete the goal.

Optionally:

- **Result (string)**: "win" or "lose" - the outcome of completing the goal.


