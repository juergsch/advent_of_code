from pathlib import Path

def load_data(data_file: Path) -> str:
    """ Loads the data from the file and returns as data stream. """
    with open(data_file, "r") as file:
        data_stream = file.read()
    return data_stream

def create_product_ids(data_stream: str) -> list[int]:
    """ Returns a list of all product IDs from a data stream. """
    ids_and_ranges = data_stream.split(",")
    ids: list[int] = []

    for item in ids_and_ranges:
        items = item.split("-")

        try:
            match len(items):
                case 1:
                    ids.append(int(item))
                case 2:
                    lower = int(items[0])
                    higher = int(items[1]) + 1
                    ids_range = list(range(lower, higher))
                    ids.extend(ids_range)
                case _:
                    raise ValueError("wrong number of arguments")
        except Exception as e:
            raise ValueError(e)

    return ids

def get_invalid_product_ids(product_ids) -> list[int]:
    """ Returns a list of all fake product IDs. """

    def is_fake(id: int) -> bool:
        id_string = str(id)
        numof_digits = len(id_string)

        if numof_digits % 2 == 1:
            return False  # odd number, correct id

        half_digits = int(numof_digits / 2)
        high_part = id_string[:half_digits]
        low_part = id_string[half_digits:]
        return low_part == high_part

    return [product_id for product_id in product_ids if is_fake(product_id)]


