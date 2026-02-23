from solar_system import SolarSystem


def get_valid_input(prompt: str) -> str:
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        print("Invalid input. Please try again.")


def main():
    solar_system = SolarSystem("planets.json")

    while True:
        print("\nSolar System Information System")
        print("1. Tell me everything about a planet")
        print("2. How massive is a planet?")
        print("3. Is something a planet?")
        print("4. How many moons does a planet have?")
        print("5. List all planets")
        print("6. Exit")

        choice = get_valid_input("Choose an option (1-6): ")

        if choice == "1":
            name = get_valid_input("Enter planet name: ")
            planet = solar_system.find_planet(name)
            if planet:
                print(planet.get_summary())
            else:
                print("Planet not found.")

        elif choice == "2":
            name = get_valid_input("Enter planet name: ")
            planet = solar_system.find_planet(name)
            if planet:
                print(f"{planet.name} has a mass of {planet.get_mass():.2e} kg")
            else:
                print("Planet not found.")

        elif choice == "3":
            name = get_valid_input("Enter name: ")
            if solar_system.is_planet(name):
                print(f"Yes, {name} is in the list of planets.")
            else:
                print(f"No, {name} is not in the list.")

        elif choice == "4":
            name = get_valid_input("Enter planet name: ")
            planet = solar_system.find_planet(name)
            if planet:
                print(f"{planet.name} has {planet.moon_count()} moon(s).")
            else:
                print("Planet not found.")

        elif choice == "5":
            print("Planets:", ", ".join(solar_system.list_planets()))

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid menu option.")


if __name__ == "__main__":
    main()
