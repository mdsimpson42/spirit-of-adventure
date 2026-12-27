# Defining a Game World

This document describes how to define a game world for the Spirit of Adventure engine.

See [template world](template-world.json) for a starter example, or browse the
[existing game files](../games/).

## The Game World

Each game file is a JSON object that defines the world.

Property names are case-sensitive and use lower-case kebab-case
(for example, `room-1`, `required-item`, `completed-text`).

The game world has these required top-level properties:

- **Title**: The Name of the Game.
- **Genre**: A short genre label for the game (for example, `Fantasy`,
`Mystery`, `Spy Thriller`).
- **Description**: A description of the game, shown when the player enters
the game world.
- **Zones**: The areas in the game. Each zone contains one or more locations.
- **Connections**: The links between locations.
- **Goals**: The objectives that drive progression.

The game world may also include:

- **Player**: Optional player metadata.
- **Inventory**: Optional starting inventory for the player.

The rest of this document describes each section.

## Zones

A zone groups one or more locations (rooms).

Each zone has the following properties:

- **id (int)**: a unique identifier for the zone.
- **name (string)**: the zone name.
- **description (string)**: a description of the zone.
- **locations (list of locations)**: one or more locations in this zone.

A zone may also include:

- **alt-names (list of strings)**: alternate names that can be used when
referring to the zone.

## Locations

Each location/room is a contained space which the player can interact with.
It can contain doors/connections, as well as items and characters.

Each location has the following properties:

- **id (int)**: a unique identifier for that room.
- **name (string)**: the name of the room.
- **description (string)**: a more detailed description of the room.

A location may also include:

- **alt-names (list of strings)**: alternate names for command matching.
- **items (list of items)**: items directly in the room.
- **containers (list of containers)**: containers in the room.
- **characters (list of characters)**: NPCs in the room.

## Connections

A connection represents a door or other connection between two rooms/locations.  
A connection has the following properties:

- **id (int)**: a unique identifier for the connection.
- **name (string)**: the name of the connection.
- **description (string)**: a more detailed description of the connection.
- **room-1 (int)**: the ID of the first room.
- **room-2 (int)**: the ID of the second room.
- **direction (string)**: the direction from room-1 to room-2.
Must be one of: `north`, `south`, `east`, `west`, `up`, `down`.

i.e. if `room-1 = 5`, `room-2 = 7`, and `direction = "north"`, then the connection
is north of room 5 and south of room 7.

A connection may also include:

- **open (boolean)**: whether the connection starts open.
- **locked (boolean)**: whether the connection starts locked.
- **key-id (int)**: the ID of the item required to unlock it.
- **no-door (boolean)** or **no_door (boolean)**: marks this as a plain connection
(not a door).
- **alt-names (list of strings)**: alternate names for command matching.
- **hidden-by (obstacle)**: hides both ends until the obstacle in `room-1` is moved.

If `key-id` is present, the connection is treated as locked until the key is used.

## Obstacles

To hide a connection, item or container, put a `hidden-by` object on the thing
you want to hide. Give the obstacle its own `id` (unique among items, containers,
rewards and obstacles), `name`, `description` and optionally `alt-names`.
For example, this entry in `connections` places a bookshelf in room 1:

```json
{
    "id": 10,
    "name": "Secret Door",
    "description": "A narrow door behind the shelves.",
    "room-1": 1,
    "room-2": 2,
    "direction": "north",
    "hidden-by": {
        "id": 101,
        "name": "Bookshelf",
        "alt-names": ["shelf"],
        "description": "Scratches run across the floor beside it."
    }
}
```

Only the bookshelf is visible at first. Neither room lists the exit, and guessing
the door's name or direction won't work. After `move the shelf` or `push bookshelf`,
the door works like any other door, in both directions. Moving the bookshelf
doesn't unlock the door or move the player. For a trap door under a rug, use
`"direction": "down"` and name the obstacle `Rug`.

Obstacles stay in the room and can only be moved aside once. They cannot be
picked up. The hidden item's `moveable` flag still controls whether it can be
picked up after it is revealed.

## Items

An item is any object in the game that a player can interact with.

An item has the following properties:

- **id (int)**: a unique identifier for the item.
- **name (string)**: the name of the item.
- **description (string)**: a more detailed description of the item.

An item may optionally have the following properties:

- **alt-names (list of strings)**: alternate names for command matching.
- **moveable (boolean)**: whether the object can be picked up (defaults to `true`).
- **destroyed-on-use (boolean)**: whether the item is consumed when used as a key.
- **use-text (string)**: custom text shown when the item is used.
- **hidden-by (obstacle)**: hides an item placed directly in a room. Not available
  for starting inventory, container contents or character rewards.

## Characters

A character is an entity that can be interacted with. They might just reply to the
player with dialogue, or may give an item(s) as a reward.

A character has the following properties:

- **id (int)**: a unique identifier for the character.
- **name (string)**: the character name.
- **description (string)**: a description of the character.
- **greeting (string)**: phrase spoken when talking to the character normally.

A character may also have the following properties:

- **required-item (int)**: ID of the item needed to earn a reward.
- **reward (item object)**: the single item given as a reward.
- **reward-phrase (string)**: phrase spoken when giving the reward.
- **post-reward-phrase (string)**: phrase spoken after reward has been given.
- **alt-description (string)**: alternate description after reward flow.
- **disappears (boolean)**: whether the character leaves after giving reward.
- **alt-names (list of strings)**: alternate names for command matching.

## Containers

A container is an item that contains other items, such as a chest or cupboard.
A container may be locked and may need to be opened to see what is inside.

Each container has the following properties:

- **id (int)**: a unique identifier for the container.
- **name (string)**: the name of the container.
- **description (string)**: a more detailed description of the container.
- **items (list of items)**: the items contained in the container.

A container may optionally have:

- **alt-names (list of strings)**: alternate names for command matching.
- **moveable (boolean)**: whether the container can be picked up.
- **open (boolean)**: whether the container starts open.
- **locked (boolean)**: whether the container starts locked.
- **key-id (int)**: the ID of the item used to unlock it.
- **hidden-by (obstacle)**: hides the container and its contents.

## Goals

Goals are tasks for the player to complete, such as picking up a certain item
or entering a specific room. These give the player a sense of progress through
the story. Goals can also end the game in either victory or defeat.

- **id (int)**: a unique identifier for the goal.
- **name (string)**: the name of the goal.
- **description (string)**: a more detailed description of the goal.
- **completed-text (string)**: text displayed when the goal is completed.

Each goal must include one of:

- **item-id (int)**: complete when the player has this item.

or:

- **room-id (int)**: complete when the player enters this room.

Optionally:

- **result (string)**: one of `continue`, `win`, or `fail` (default is `continue`).

## Optional Player and Inventory

Top-level optional properties:

- **player.name (string)**: a fixed player name.
- **player.description (string)**: custom text for the `who am i` command.
- **player.player-name (boolean)**: if true, the engine prompts the player for a
    character name when the game loads and stores the entered name.
- **inventory (list of items)**: items the player starts with.

## Minimal Example

```json
{
    "title": "Example World",
    "genre": "Adventure",
    "description": "A tiny game world.",
    "zones": [
        {
            "id": 1,
            "name": "Start Area",
            "description": "The opening zone.",
            "locations": [
                {
                    "id": 1,
                    "name": "Yard",
                    "description": "A quiet yard.",
                    "items": [
                        {
                            "id": 100,
                            "name": "Brass Key",
                            "description": "A small brass key.",
                            "moveable": true
                        }
                    ]
                },
                {
                    "id": 2,
                    "name": "Shed",
                    "description": "A wooden shed."
                }
            ]
        }
    ],
    "connections": [
        {
            "id": 10,
            "name": "Shed Door",
            "description": "A simple door.",
            "room-1": 1,
            "room-2": 2,
            "direction": "north",
            "locked": true,
            "key-id": 100
        }
    ],
    "goals": [
        {
            "id": 1,
            "name": "Reach the Shed",
            "description": "Enter the shed.",
            "completed-text": "You made it into the shed.",
            "room-id": 2,
            "result": "win"
        }
    ]
}
```
