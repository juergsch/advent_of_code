from .junction_box import JunctionBox
from .pairs import Pair

Circuit = list[JunctionBox]

class CircuitModel:
    """ Represents a circuit model """

    def __init__(self, circuit_list: list[Circuit] | None =  None):
        self.circuit_list: list[Circuit] = circuit_list if circuit_list is not None else []

    def __getitem__(self, key) -> 'list[Circuit] | "CircuitModel"':
        if isinstance(key, slice):
            # return a NEW object with the sliced list
            return CircuitModel(self.circuit_list[key])
        else:
            # allow normal indexing
            return self.circuit_list[key]

    def __len__(self) -> int:
        return len(self.circuit_list)

    def new_circuit(self) -> Circuit:
        new_circuit = Circuit()
        self.circuit_list.append(new_circuit)
        return new_circuit

    def get_circuit_with_junction_box(self, junction_box: JunctionBox) -> Circuit | None:
        for circuit in self.circuit_list:
            if junction_box in circuit:
                return circuit
        return None

    def get_connected_junction_boxes(self) -> list[JunctionBox]:
        full_list = []
        for circuit in self.circuit_list:
            full_list.extend(circuit)
        return full_list

    def sort(self, reverse: bool) -> "CircuitModel":
        self.circuit_list = sorted(self.circuit_list, key=lambda circuit: len(circuit), reverse=reverse)
        return self

    def connect_pairs(self, pairs: list[Pair]) -> "CircuitModel" :
        for pair in pairs:
            circuit_with_junction_box_1 = self.get_circuit_with_junction_box(pair.jb1)
            circuit_with_junction_box_2 = self.get_circuit_with_junction_box(pair.jb2)

            match (circuit_with_junction_box_1 is not None, circuit_with_junction_box_2 is not None):
                case (False, False):
                    circuit = self.new_circuit()
                    circuit.append(pair.jb1)
                    circuit.append(pair.jb2)

                case (True, False):
                    circuit_with_junction_box_1.append(pair.jb2)

                case (False, True):
                    circuit_with_junction_box_2.append(pair.jb1)

                case (True, True):
                    # add all elements from circuit_with_junction_box_2 to circuit_with_junction_box_1
                    if circuit_with_junction_box_1 != circuit_with_junction_box_2:
                        circuit_with_junction_box_1.extend(circuit_with_junction_box_2)
                        self.circuit_list.remove(circuit_with_junction_box_2)
        return self

