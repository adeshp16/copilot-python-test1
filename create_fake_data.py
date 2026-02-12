#!/usr/bin/env python3
"""
Generate fake data using the Faker library and save it to a CSV file.
"""

import csv
from faker import Faker

def generate_fake_data(rows: int = 10) -> list:
    """
    Generate fake data using the Faker library.

    :param rows: Number of rows of fake data to generate.
    :return: A list of dictionaries containing fake data.
    """
    fake = Faker()
    data = []
    for _ in range(rows):
        data.append({
            "Name": fake.name(),
            "Email": fake.email(),
            "Phone": fake.phone_number(),
            "Address": fake.address().replace("\n", ", "),
        })
    return data

def save_to_csv(data: list, output_file: str):
    """
    Save the fake data to a CSV file.

    :param data: A list of dictionaries containing fake data.
    :param output_file: The file path to save the CSV.
    """
    try:
        with open(output_file, mode="w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        print(f"Data saved to {output_file}")
    except Exception as e:
        print(f"Error saving to CSV: {e}")

def main():
    """Main entry point."""
    print("Generating fake data...")
    fake_data = generate_fake_data(10)  # Generate 10 rows of fake data
    save_to_csv(fake_data, "fake_data.csv")

if __name__ == "__main__":
    main()