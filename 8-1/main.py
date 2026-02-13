from pathlib import Path
import math
from src.junction_box import load_junction_boxes
from src.pairs import Pairs
from src.circuits import CircuitModel

TEST = False
DATA_FILE = Path("junction_boxes_coordinates_test.txt") if TEST else Path("junction_boxes_coordinates.txt")
NUMOF_CONNECTIONS_TO_CONSIDER = 10 if TEST else 1000
NUMOF_CIRCUITS_SIZES_TO_MULTIPLY = 3

junction_boxes = load_junction_boxes(DATA_FILE)

possible_pairs = Pairs()
possible_pairs.create_pairs(junction_boxes)
possible_pairs.sort()
print(f"Total number of pairs {len(possible_pairs)}")

circuits = CircuitModel()
circuits.connect_pairs(possible_pairs[:NUMOF_CONNECTIONS_TO_CONSIDER])
circuits.sort(reverse=True)
print(f"Number of circuits: {len(circuits)}")

longest_circuits_lengths = (len(circuit) for circuit in circuits[:NUMOF_CIRCUITS_SIZES_TO_MULTIPLY])
multiplied_circuit_sizes = math.prod(longest_circuits_lengths)
for i, circuit in enumerate(circuits):
    print(f"Circuit {i} has {len(circuit)} junction boxes.")
print(f"Muliplied number of boxes for the {NUMOF_CIRCUITS_SIZES_TO_MULTIPLY} largest circuits is: {multiplied_circuit_sizes}")
number_of_connected_junction_boxed = len(circuits.get_connected_junction_boxes())
print(f"Total number of connected boxes: {number_of_connected_junction_boxed}")
print(f"Number of unconnected boxes: {len(junction_boxes) - number_of_connected_junction_boxed}")