# Program to Identify Common Plastics Using Recycling Codes

recycling_codes = {
    1: {
        "Polymer": "PET (Polyethylene Terephthalate)",
        "Products": "Soft drink bottles, food packaging",
        "Recyclability": "Widely recyclable",
        "Remarks": "Can release harmful chemicals if reused excessively"
    },
    2: {
        "Polymer": "HDPE (High-Density Polyethylene)",
        "Products": "Milk jugs, detergent bottles, pipes",
        "Recyclability": "Widely recyclable",
        "Remarks": "Durable and safe, low environmental impact if recycled"
    },
    3: {
        "Polymer": "PVC (Polyvinyl Chloride)",
        "Products": "Pipes, window frames, flooring",
        "Recyclability": "Limited recyclability",
        "Remarks": "Can release toxic chemicals during disposal"
    },
    4: {
        "Polymer": "LDPE (Low-Density Polyethylene)",
        "Products": "Plastic bags, film wrap, squeezable bottles",
        "Recyclability": "Recyclable in some areas",
        "Remarks": "Lightweight but contributes to litter and pollution"
    },
    5: {
        "Polymer": "PP (Polypropylene)",
        "Products": "Bottle caps, straws, food containers",
        "Recyclability": "Recyclable, but less common",
        "Remarks": "Strong and heat-resistant, relatively eco-friendly"
    },
    6: {
        "Polymer": "PS (Polystyrene)",
        "Products": "Disposable cups, plates, foam packaging",
        "Recyclability": "Rarely recycled",
        "Remarks": "Non-biodegradable, harmful to marine life"
    },
    7: {
        "Polymer": "Other (Includes Polycarbonate, Bioplastics)",
        "Products": "Baby bottles, electronics, medical equipment",
        "Recyclability": "Varies depending on type",
        "Remarks": "May contain BPA or other harmful additives"
    }
}

# Menu-driven program
print("Recycling Codes (1–7):")
print("1 - PET\n2 - HDPE\n3 - PVC\n4 - LDPE\n5 - PP\n6 - PS\n7 - Other")

try:
    code = int(input("\nEnter recycling code (1–7): "))
    if code in recycling_codes:
        info = recycling_codes[code]
        print(f"\nRecycling Code {code} Information:")
        print(f"Polymer Name: {info['Polymer']}")
        print(f"Common Products: {info['Products']}")
        print(f"Recyclability: {info['Recyclability']}")
        print(f"Environmental Remarks: {info['Remarks']}")
    else:
        print("Invalid code. Please enter a number between 1 and 7.")
except ValueError:
    print("Invalid input. Please enter a numeric code.")
