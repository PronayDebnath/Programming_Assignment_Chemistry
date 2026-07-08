# Interactive Periodic Element Information Program

periodic_table = {
    "Na": {
        "Atomic Number": 11,
        "Atomic Mass": 22.99,
        "Group": "Group 1 (Alkali Metal)",
        "Period": 3,
        "Electronic Configuration": "[Ne] 3s1",
        "Common Oxidation State": "+1",
        "Engineering Application": "Used in street lighting (sodium vapor lamps)"
    },
    "Fe": {
        "Atomic Number": 26,
        "Atomic Mass": 55.85,
        "Group": "Group 8 (Transition Metal)",
        "Period": 4,
        "Electronic Configuration": "[Ar] 3d6 4s2",
        "Common Oxidation State": "+2, +3",
        "Engineering Application": "Used in construction (steel manufacturing)"
    },
    "Cl": {
        "Atomic Number": 17,
        "Atomic Mass": 35.45,
        "Group": "Group 17 (Halogen)",
        "Period": 3,
        "Electronic Configuration": "[Ne] 3s2 3p5",
        "Common Oxidation State": "-1",
        "Engineering Application": "Used in water purification (chlorination)"
    },
    "Cu": {
        "Atomic Number": 29,
        "Atomic Mass": 63.55,
        "Group": "Group 11 (Transition Metal)",
        "Period": 4,
        "Electronic Configuration": "[Ar] 3d10 4s1",
        "Common Oxidation State": "+1, +2",
        "Engineering Application": "Used in electrical wiring (high conductivity)"
    }
}

# User input
symbol = input("Enter element symbol (e.g., Na, Fe, Cl, Cu): ")

# Display information
if symbol in periodic_table:
    print(f"\nElement Information for {symbol}:")
    for key, value in periodic_table[symbol].items():
        print(f"{key}: {value}")
else:
    print("Element not found in database.")
