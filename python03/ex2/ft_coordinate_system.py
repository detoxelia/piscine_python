import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        s: str = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )

        coordinates: list[str] = s.split(",")

        if len(coordinates) != 3:
            print("Invalid syntax")
            continue

        try:
            x: float = float(coordinates[0])
            y: float = float(coordinates[1])
            z: float = float(coordinates[2])

            return (x, y, z)

        except ValueError:
            for coordinate in coordinates:
                try:
                    float(coordinate)
                except ValueError as error:
                    print(
                        f"Error on parameter "
                        f"'{coordinate.strip()}': {error}"
                    )
                    break


def main() -> None:
    print("=== Game Coordinate System ===")

    print("Get a first set of coordinates")
    pos1: tuple[float, float, float] = get_player_pos()

    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")

    distance: float = math.sqrt(
        pos1[0] ** 2 + pos1[1] ** 2 + pos1[2] ** 2
    )
    print(f"Distance to center: {round(distance, 4)}")

    print("Get a second set of coordinates")
    pos2: tuple[float, float, float] = get_player_pos()

    distance = math.sqrt(
        (pos2[0] - pos1[0]) ** 2
        + (pos2[1] - pos1[1]) ** 2
        + (pos2[2] - pos1[2]) ** 2
    )

    print(
        f"Distance between the 2 sets of coordinates: "
        f"{round(distance, 4)}"
    )


if __name__ == "__main__":
    main()
