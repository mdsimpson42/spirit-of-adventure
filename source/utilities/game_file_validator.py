"""Cross-reference validator for Spirit of Adventure game files.

This checker complements JSON Schema by validating relationships between IDs,
for example room references in connections and item references in key fields.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _iter_item_like_nodes(world: dict[str, Any]) -> list[dict[str, Any]]:
    """Collect all item-like objects that can be referenced by ID.

    Args:
        world (dict[str, Any]): Parsed world JSON object.

    Returns:
        list[dict[str, Any]]: Item-like nodes from inventory, rooms, containers, and rewards.
    """
    nodes: list[dict[str, Any]] = []

    for item in world.get("inventory", []):
        if isinstance(item, dict):
            nodes.append(item)

    for zone in world.get("zones", []):
        if not isinstance(zone, dict):
            continue

        for room in zone.get("locations", []):
            if not isinstance(room, dict):
                continue

            for item in room.get("items", []):
                if isinstance(item, dict):
                    nodes.append(item)

            for container in room.get("containers", []):
                if not isinstance(container, dict):
                    continue
                nodes.append(container)

                for item in container.get("items", []):
                    if isinstance(item, dict):
                        nodes.append(item)

            for character in room.get("characters", []):
                if not isinstance(character, dict):
                    continue

                reward = character.get("reward")
                if isinstance(reward, dict):
                    nodes.append(reward)

    return nodes


def _collect_ids(nodes: list[dict[str, Any]]) -> set[int]:
    """Collect integer IDs from object nodes.

    Args:
        nodes (list[dict[str, Any]]): List of JSON object nodes.

    Returns:
        set[int]: Distinct integer IDs found in the nodes.
    """
    ids: set[int] = set()
    for node in nodes:
        node_id = node.get("id")
        if isinstance(node_id, int):
            ids.add(node_id)
    return ids


def _find_duplicate_ids(nodes: list[dict[str, Any]], label: str) -> list[str]:
    """Find duplicate IDs in a list of object nodes.

    Args:
        nodes (list[dict[str, Any]]): List of JSON object nodes.
        label (str): Label used in error messages.

    Returns:
        list[str]: Duplicate-ID error messages.
    """
    counts: dict[int, int] = {}
    for node in nodes:
        node_id = node.get("id")
        if isinstance(node_id, int):
            counts[node_id] = counts.get(node_id, 0) + 1

    duplicates = [node_id for node_id, count in counts.items() if count > 1]
    duplicates.sort()
    return [f"Duplicate {label} id: {node_id}" for node_id in duplicates]


def validate_world(world: dict[str, Any]) -> list[str]:
    """Validate semantic cross-references in a parsed world object.

    Args:
        world (dict[str, Any]): Parsed world JSON object.

    Returns:
        list[str]: Validation error messages. Empty when valid.
    """
    errors: list[str] = []

    zones = [z for z in world.get("zones", []) if isinstance(z, dict)]
    zone_errors = _find_duplicate_ids(zones, "zone")
    errors.extend(zone_errors)

    rooms: list[dict[str, Any]] = []
    for zone in zones:
        for room in zone.get("locations", []):
            if isinstance(room, dict):
                rooms.append(room)

    room_errors = _find_duplicate_ids(rooms, "room")
    errors.extend(room_errors)

    room_ids = _collect_ids(rooms)

    item_like_nodes = _iter_item_like_nodes(world)
    item_errors = _find_duplicate_ids(item_like_nodes, "item/container/reward")
    errors.extend(item_errors)

    item_ids = _collect_ids(item_like_nodes)

    # Obstacles share item IDs but cannot be carried as keys, rewards or goal items.
    targets = list(world.get("connections", []))
    for room in rooms:
        targets.extend(room.get("items", []))
        targets.extend(room.get("containers", []))

    obstacles = [
        target["hidden-by"] for target in targets
        if isinstance(target, dict) and isinstance(target.get("hidden-by"), dict)
    ]
    errors.extend(_find_duplicate_ids(obstacles, "obstacle"))
    for obstacle_id in sorted(_collect_ids(obstacles) & item_ids):
        errors.append(f"Obstacle id {obstacle_id} is already used by an item, container or reward")

    for connection in world.get("connections", []):
        if not isinstance(connection, dict):
            continue

        room_1 = connection.get("room-1")
        room_2 = connection.get("room-2")

        if isinstance(room_1, int) and room_1 not in room_ids:
            errors.append(
                f"Connection id {connection.get('id')} references unknown room-1: {room_1}"
            )

        if isinstance(room_2, int) and room_2 not in room_ids:
            errors.append(
                f"Connection id {connection.get('id')} references unknown room-2: {room_2}"
            )

        key_id = connection.get("key-id")
        if isinstance(key_id, int) and key_id not in item_ids:
            errors.append(
                f"Connection id {connection.get('id')} references unknown key-id item: {key_id}"
            )

    for room in rooms:
        for container in room.get("containers", []):
            if not isinstance(container, dict):
                continue

            key_id = container.get("key-id")
            if isinstance(key_id, int) and key_id not in item_ids:
                errors.append(
                    f"Container id {container.get('id')} references unknown key-id item: {key_id}"
                )

        for character in room.get("characters", []):
            if not isinstance(character, dict):
                continue

            required_item = character.get("required-item")
            if isinstance(required_item, int) and required_item not in item_ids:
                errors.append(
                    f"Character id {character.get('id')} references unknown required-item: {required_item}"
                )

    for goal in world.get("goals", []):
        if not isinstance(goal, dict):
            continue

        room_id = goal.get("room-id")
        if isinstance(room_id, int) and room_id not in room_ids:
            errors.append(
                f"Goal id {goal.get('id')} references unknown room-id: {room_id}"
            )

        item_id = goal.get("item-id")
        if isinstance(item_id, int) and item_id not in item_ids:
            errors.append(
                f"Goal id {goal.get('id')} references unknown item-id: {item_id}"
            )

    return errors


def validate_file(file_path: Path) -> list[str]:
    """Load and validate one world file.

    Args:
        file_path (Path): Path to a world JSON file.

    Returns:
        list[str]: Validation error messages. Empty when valid.
    """
    try:
        with file_path.open("r", encoding="utf-8") as handle:
            world = json.load(handle)
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON: {exc}"]
    except OSError as exc:
        return [f"Could not read file: {exc}"]

    if not isinstance(world, dict):
        return ["Top-level JSON must be an object."]

    return validate_world(world)


def _discover_game_files(root: Path) -> list[Path]:
    """Find all game JSON files in the games directory.

    Args:
        root (Path): Repository root path.

    Returns:
        list[Path]: Sorted list of discovered game files.
    """
    games_dir = root / "games"
    if not games_dir.is_dir():
        return []

    return sorted(path for path in games_dir.glob("*.json") if path.is_file())


def main() -> int:
    """Run validator CLI.

    Returns:
        int: Process exit code.
    """
    parser = argparse.ArgumentParser(
        description="Validate Spirit of Adventure game files for cross-reference integrity."
    )
    parser.add_argument(
        "files",
        nargs="*",
        help="Relative or absolute paths to game JSON files.",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Validate every JSON file in the games folder.",
    )

    args = parser.parse_args()
    repo_root = Path(__file__).resolve().parents[2]

    selected_files: list[Path] = []
    if args.all or not args.files:
        selected_files = _discover_game_files(repo_root)
    else:
        for raw_path in args.files:
            candidate = Path(raw_path)
            if not candidate.is_absolute():
                candidate = (repo_root / candidate).resolve()
            selected_files.append(candidate)

    if not selected_files:
        print("No game files found to validate.")
        return 1

    total_errors = 0
    for file_path in selected_files:
        errors = validate_file(file_path)
        if errors:
            print(f"FAIL: {file_path}")
            for error in errors:
                print(f"  - {error}")
            total_errors += len(errors)
        else:
            print(f"PASS: {file_path}")

    if total_errors == 0:
        print("\nAll selected game files passed cross-reference validation.")
        return 0

    print(f"\nFound {total_errors} cross-reference issue(s).")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
