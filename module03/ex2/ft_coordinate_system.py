#!/usr/bin/env python3
import math


def get_player_pos() -> tuple[float, float, float] | None:
    while True:
        try:
            x, y, z = input("Enter new coordinates as floats"
                            " in format 'x,y,z': ").split(',')
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        except ValueError:
            print("Invalid syntax")
            continue
        try:
            for i in (x, y, z):
                float(i)
            break
        except ValueError as error:
            print(f"Error on parameter '{i}': {error}")
    x1 = float(x)
    y1 = float(y)
    z1 = float(z)
    return (x1, y1, z1)


def ft_coordinate_system() -> None:

    print("=== Game Coordinate System ===")

    print()
    print("Get a first set of coordinates")
    coords = get_player_pos()
    if coords is None:
        return
    x1, y1, z1 = coords
    print(f"Got a first tuple: ({x1}, {y1}, {z1})")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")

    center_distance: float = math.sqrt((x1-0.0)**2 + (y1-0.0)**2 + (z1-0.0)**2)
    print(f"Distance to center: {center_distance:.4f}")

    print()
    print("Get a second set of coordinates")
    coords2 = get_player_pos()
    if coords2 is None:
        return
    x2, y2, z2 = coords2

    distance: float = math.sqrt((x1-x2)**2 + (y1-y2)**2 + (z1-z2)**2)
    print(f"Distance between the 2 sets of coordinates: {distance:.4f}")


if __name__ == "__main__":
    ft_coordinate_system()
