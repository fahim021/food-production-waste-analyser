import csv
import sys


def check_waste_status(waste_percentage):
    # Return a status using the project's waste thresholds
    if waste_percentage <= 2:
        return "Excellent"
    elif waste_percentage <= 5:
        return "Acceptable"
    else:
        return "High Waste"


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

            if produced_units > 0:
                waste_percentage = (waste_units / produced_units) * 100
                status = check_waste_status(waste_percentage)
                print(f"Waste percentage: {waste_percentage:.2f}%")
                print("Status:", status)
            else:
                print("Waste percentage: N/A (production must be above zero)")
                print("Status: N/A")

            print()

except FileNotFoundError:
    print(f"Error: {input_file} was not found.")