# Takes input from users and converts between different units of measurement.
class UnitConvert:

    @staticmethod
    def menu():
        print("\nUnit Conversion Menu:")
        print("a. Distance KM → Miles")
        print("b. Distance Miles → KM")
        print("c. Weight KG → lbs")
        print("d. Weight lbs → KG")
        print("e. Temperature °C → °F")
        print("f. Temperature °F → °C")
        print("z. Exit")

    @staticmethod
    def get_float():
        while True:
            try:
                _unit = float(input("Enter a value for your unit: "))
            except ValueError:
                print("Please enter a valid value. Integer or decimal!")
                continue
            return _unit


while True:
    UnitConvert.menu()
    try:
        unit = input("Enter your unit conversion label: ").lower().strip()
    except ValueError:
        print("Please enter a valid a-z label")
        continue

    if unit == "a":
        km = UnitConvert.get_float()
        # Distance KM → Miles
        mile = km * 0.621371
        print(f"{km} km = {mile} miles")

    elif unit == "b":
        # Distance Miles → KM
        mile = UnitConvert.get_float()
        km = mile * 1.60934
        print(f"{mile} miles = {km} km")

    elif unit == "c":
        # Weight KG → lbs
        kg = UnitConvert.get_float()
        lbs = kg * 2.20462
        print(f"{kg} km = {lbs} lbs")

    elif unit == "d":
        # Weight lbs → KG
        lbs = UnitConvert.get_float()
        kg = lbs * 0.453592
        print(f"{lbs} lbs = {kg} kg")

    elif unit == "e":
        # Temperature °C → °F
        c = UnitConvert.get_float()
        f = (c * 9/5) + 32
        print(f"{c} °C = {f} °F")

    elif unit == "f":
        # Temperature °F → °C
        f = UnitConvert.get_float()
        c = (f - 32) * 5/9
        print(f"{f}°F = {c} °C")

    elif unit == "z":
        print("Exiting the program.")
        break

    else:
        print("⚠️ Invalid choice. Please enter a valid (a-f label) or z to exit.")
        continue