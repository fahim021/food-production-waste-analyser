import csv
import sys

# Check whether an input file was provided
if len(sys.argv) < 2:
    print("Please provide an input CSV file.")
    print("Example: python food_waste_analyser.py production_data.csv")
    sys.exit()

input_file = sys.argv[1]

try:
    # Open and read the CSV file
    with open(input_file, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        print("FOOD PRODUCTION DATA")
        print("-" * 40)

        # Process every row in the file
        for row in reader:
            print(row)

except FileNotFoundError:
    print(f"Error: {input_file} was not found.")