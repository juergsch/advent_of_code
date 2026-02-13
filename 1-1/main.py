from pathlib import Path

TEST = False

DATA_FILE = Path("rotations_test.txt") if TEST else Path("rotations.txt")
DIAL_START_POSITION = 50
NUMOF_DIAL_POSITIONS = 100

def load_rotations_from_file(path: Path) -> list[str]:
    with open(path, "r") as file:
        data = list(file)
    return [item.strip() for item in data]  # cleanup

def get_rotation_value(rotation: str) -> int:
    value = int(rotation[1:])
    positive = rotation[0] == "R"
    print(f"{rotation =}, {positive =}, {value =}")
    return value if positive else -value

def calculate_number_of_zeros(start_value: int, rotations: list[str]) -> int:
    number_of_zeros = 0
    value = start_value
    for rotation in rotations:

        # dial
        value += get_rotation_value(rotation)
        print(f"raw: {value}")

        # wrap around 0 .. 99
        value = value % NUMOF_DIAL_POSITIONS
        print(f"{value =}")

        # count zeros
        if value == 0:
            number_of_zeros += 1

    return number_of_zeros

# Program start
rotations = load_rotations_from_file(DATA_FILE)
number_of_zeros = calculate_number_of_zeros(DIAL_START_POSITION, rotations)
print(f"The code is: {number_of_zeros}")
