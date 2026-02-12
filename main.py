#!/usr/bin/env python3
"""
Fake Data Generator Application
"""

from fake_data_generator import FakeDataGenerator

def main():
    """Main entry point."""
    print("Fake Data Generator App")
    generator = FakeDataGenerator()
    generator.run()


if __name__ == "__main__":
    main()