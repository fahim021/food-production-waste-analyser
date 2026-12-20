import csv
import sys

# Check whether an input file was provided
if len(sys.argv) < 2:
    print("Please provide an input CSV file.")
    print("Example: python food_waste_analyser.py production_data.csv")
    sys.exit()

input_file = sys.argv[1]

try:
    with open(input_file, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        print("FOOD PRODUCTION DATA")
        print("-" * 40)

        for row in reader:
            # Read the product and quantities
            product = row["product"]
            produced_units = int(row["produced_units"])
            waste_units = int(row["waste_units"])

            # Calculate good units
            good_units = produced_units - waste_units

            print(product, "- Good units:", good_units)

            # Calculate waste percentage
            if produced_units > 0:
                waste_percentage = (waste_units / produced_units) * 100
                print(f"Waste percentage: {waste_percentage:.2f}%")
            else:
                print("Waste percentage: N/A (production must be above zero)")

            print()

except FileNotFoundError:
    print(f"Error: {input_file} was not found.")