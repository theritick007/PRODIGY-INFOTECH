"""
Task-01: Build a Temperature Conversion Program
Converts temperatures between Celsius, Fahrenheit, and Kelvin scales.
"""

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin"""
    return celsius + 273.15

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

def fahrenheit_to_kelvin(fahrenheit):
    """Convert Fahrenheit to Kelvin"""
    celsius = fahrenheit_to_celsius(fahrenheit)
    return celsius_to_kelvin(celsius)

def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius"""
    return kelvin - 273.15

def kelvin_to_fahrenheit(kelvin):
    """Convert Kelvin to Fahrenheit"""
    celsius = kelvin_to_celsius(kelvin)
    return celsius_to_fahrenheit(celsius)

def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("    TEMPERATURE CONVERSION PROGRAM")
    print("="*50)
    print("1. Celsius to Fahrenheit and Kelvin")
    print("2. Fahrenheit to Celsius and Kelvin")
    print("3. Kelvin to Celsius and Fahrenheit")
    print("4. Exit")
    print("="*50)

def main():
    """Main program loop"""
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == '1':
            try:
                celsius = float(input("Enter temperature in Celsius: "))
                fahrenheit = celsius_to_fahrenheit(celsius)
                kelvin = celsius_to_kelvin(celsius)
                print(f"\n{celsius}°C = {fahrenheit:.2f}°F = {kelvin:.2f}K")
            except ValueError:
                print("Invalid input! Please enter a valid number.")

        elif choice == '2':
            try:
                fahrenheit = float(input("Enter temperature in Fahrenheit: "))
                celsius = fahrenheit_to_celsius(fahrenheit)
                kelvin = fahrenheit_to_kelvin(fahrenheit)
                print(f"\n{fahrenheit}°F = {celsius:.2f}°C = {kelvin:.2f}K")
            except ValueError:
                print("Invalid input! Please enter a valid number.")

        elif choice == '3':
            try:
                kelvin = float(input("Enter temperature in Kelvin: "))
                celsius = kelvin_to_celsius(kelvin)
                fahrenheit = kelvin_to_fahrenheit(kelvin)
                print(f"\n{kelvin}K = {celsius:.2f}°C = {fahrenheit:.2f}°F")
            except ValueError:
                print("Invalid input! Please enter a valid number.")

        elif choice == '4':
            print("Thank you for using Temperature Conversion Program!")
            break

        else:
            print("Invalid choice! Please enter 1-4.")

if __name__ == "__main__":
    main()
