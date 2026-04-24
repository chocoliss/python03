import math


def get_player_pos() -> tuple:
    while True:
        user_input = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )

        parts = user_input.split(",")

        if len(parts) != 3:
            print("Invalid syntax")
            continue

        try:
            x = float(parts[0])
            y = float(parts[1])
            z = float(parts[2])
        except ValueError as err:
            value = str(err).split("'")[1]
            print(f"Error on parameter '{value}': {err}")
            continue

        return (x, y, z)


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")

    x, y, z = get_player_pos()
    coords1 = (x, y, z)

    print(f"Got a first tuple: {coords1}")
    print(f"It includes: X={x}, Y={y}, Z={z}")
    print(f"Distance to center: {round(math.sqrt(x**2 + y**2 + z**2), 4)}")

    print("Get a second set of coordinates")

    a, b, c = get_player_pos()

    dist = math.sqrt((a - x)**2 + (b - y)**2 + (c - z)**2)
    print(f"Distance between the 2 sets of coordinates: {round(dist, 4)}")
