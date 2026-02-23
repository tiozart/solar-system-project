class Planet:
    def __init__(self, name: str, mass: float, distance_from_sun: float, moons: list):
        self.name = name
        self.mass = mass
        self.distance_from_sun = distance_from_sun
        self.moons = moons

    def get_summary(self) -> str:
        return (
            f"Planet: {self.name}\n"
            f"Mass: {self.mass:.2e} kg\n"
            f"Distance from Sun: {self.distance_from_sun:.2e} km\n"
            f"Moons: {', '.join(self.moons) if self.moons else 'None'}"
        )

    def get_mass(self) -> float:
        return self.mass

    def moon_count(self) -> int:
        return len(self.moons)
