import unittest
from solar_system import SolarSystem


class TestSolarSystem(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.solar_system = SolarSystem("planets.json")

    def test_planet_exists(self):
        self.assertTrue(self.solar_system.is_planet("Earth"))

    def test_planet_not_exists(self):
        self.assertFalse(self.solar_system.is_planet("Pluto"))

    def test_moon_count(self):
        earth = self.solar_system.find_planet("Earth")
        self.assertEqual(earth.moon_count(), 1)

    def test_mass(self):
        neptune = self.solar_system.find_planet("Neptune")
        self.assertAlmostEqual(neptune.get_mass(), 1.02e26)


if __name__ == "__main__":
    unittest.main()
