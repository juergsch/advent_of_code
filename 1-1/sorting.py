autos = [
    {"marke" : "vw", "preis": 1000},
    {"marke" : "mercedes", "preis": 20000},
    {"marke" : "bmw", "preis": 500000},
]

def get_parameter(auto):
    return auto["preis"]

sortiert = sorted(autos, key=lambda x: x["preis"], reverse=True)

for auto in sortiert:
    print(auto)