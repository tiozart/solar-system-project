import json
from planet import Planet


class SolarSystem:
    def __init__(self, data_file: str):
        self.planets = []
        self.load_data(data_file)

    def load_data(self, data_file: str):
        with open(data_file, "r") as file:
            data = json.load(file)
            for item in data:
                planet = Planet(
                    item["name"],
                    item["mass"],
                    item["distance_from_sun"],
                    item["moons"],
                )
                self.planets.append(planet)

    def find_planet(self, name: str):
        for planet in self.planets:
            if planet.name.lower() == name.lower():
                return planet
        return None

    def is_planet(self, name: str) -> bool:
        return self.find_planet(name) is not None

    def list_planets(self):
        return [planet.name for planet in self.planets]
