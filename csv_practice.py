# Reflection

# 1: Python and Excel can both be used for data analysis, but they have different strengths. Excel is user-friendly and great for quick visualizations and small datasets, while Python is more powerful for handling large datasets, automating tasks, and performing complex analyses.
# 2: A real business example that would benefit from an append log file is an e-commerce company tracking daily sales revenue. By appending the total revenue to a log file each day, the company can easily monitor trends over time, identify peak sales periods, and make informed business decisions based on historical data.

# Exercise 2: 

import csv

# Open the sales.csv file and read each row
with open("Documents/ism2411/unit4/data/sales.csv", "r") as file:
    reader = csv.reader(file)

    # Print every row, including the header
    for row in reader:
        print(row)

# Exercise 3:

import csv

# Open the sales.csv file
with open("Documents/ism2411/unit4/data/sales.csv", "r") as file:
    reader = csv.reader(file)

    # Store and print the header separately
    header = next(reader)
    print("Header:", header)

    # Print the remaining data rows
    for row in reader:
        print(row)

# Exercise 4:

import csv

# Keep track of overall revenue
total_revenue = 0

# Open the sales.csv file
with open("Documents/ism2411/unit4/data/sales.csv", "r") as file:
    reader = csv.reader(file)

    # Skip the header row
    header = next(reader)

    # Loop through each data row
    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        # Calculate the total for each product
        line_total = price * quantity

        # Add to overall revenue
        total_revenue += line_total

        # Print each line
        print(f"{product}: {quantity} units × ${price:.2f} = ${line_total:.2f}")

# Print overall revenue
print("------------------------------")
print(f"Total revenue: ${total_revenue:.2f}")

# Exercise 5:

import csv

# Count original and cleaned rows
original_count = 0
written_count = 0

# Open the original sales file
with open("Documents/ism2411/unit4/data/sales.csv", "r") as infile:
    reader = csv.reader(infile)

    # Skip the header
    header = next(reader)

    # Create the new cleaned CSV file
    with open("Documents/ism2411/unit4/data/cleaned.csv", "w", newline="") as outfile:
        writer = csv.writer(outfile)

        # Write the new header
        writer.writerow(["Product", "Price", "Qty", "Total"])

        # Read and filter each order
        for row in reader:
            original_count += 1

            product = row[0]
            price = float(row[1])
            quantity = int(row[2])

            total = price * quantity

            # Only write orders greater than $100
            if total > 100:
                writer.writerow([product, price, quantity, total])
                written_count += 1

# Print the results
print("Original rows:", original_count)
print("Rows written:", written_count)

# Exercise 6:

import csv

total_revenue = 0

with open("Documents/ism2411/unit4/data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        line_total = price * quantity
        total_revenue += line_total

        print(f"{product}: {quantity} units × ${price:.2f} = ${line_total:.2f}")

print("------------------------------")
print(f"Total revenue: ${total_revenue:.2f}")

# Comparison:
# csv.reader uses column indexes, so I prefer it for simple CSV files with fixed column positions.
# csv.DictReader uses column names, so I prefer it when I want code that is easier to read and understand.

# Exercise 7:

import csv

# Create an empty summary dictionary
summary = {}

# Open the sales.csv file
with open("Documents/ism2411/unit4/data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    # Loop through each row
    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])

        # Calculate revenue for each row
        total = price * quantity

        # Add revenue to the product's total
        summary[product] = summary.get(product, 0) + total

# Print the summary sorted by product name
print("Sales Summary by Product")
print("------------------------")

for product in sorted(summary):
    print(f"{product}: ${summary[product]:.2f}")

# Exercise 8:

import csv
from datetime import datetime

# Calculate total revenue
total_revenue = 0

with open("Documents/ism2411/unit4/data/sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        price = float(row["price"])
        quantity = int(row["quantity"])

        total = price * quantity
        total_revenue += total

# Get the current date and time
timestamp = datetime.now()

# Append the timestamp and revenue to the log file
with open("Documents/ism2411/unit4/data/run_log.txt", "a") as logfile:
    logfile.write(f"{timestamp} - Total Revenue: ${total_revenue:.2f}\n")

print("Run log updated successfully!")
print(f"Total revenue: ${total_revenue:.2f}")
