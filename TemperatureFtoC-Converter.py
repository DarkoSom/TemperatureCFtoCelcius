import time
import sys

# ----------- utility functions (extra stuff) -------------
def slow_print(text, delay=0.02):

    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def line():

    print("-" * 45)


# ----------- conversion logic ----------------------------
def celsius_to_fahrenheit(c):

    f = (c * 9 / 5) + 32
    return f


def fahrenheit_to_celsius(f):

    c = (f - 32) * 5 / 9
    return c


# ----------- input handling ------------------------------
def get_temperature_value():

    while True:
        user_input = input("Enter the temperature value: ")

        try:
            value = float(user_input)
            return value
        except ValueError:
            print("❌ Invalid input. Please enter a number.")


def get_temperature_type():

    while True:
        temp_type = input("Is this Celsius (C) or Fahrenheit (F)? ").strip().upper()

        if temp_type == "C" or temp_type == "F":
            return temp_type
        else:
            print("❌ Please type only C or F.")


# ----------- main program -------------------------------
def main():
    # Intro
    line()
    slow_print("🌡️  Welcome to the Temperature Converter")
    line()

    # Extra explanation (not really needed)
    print("This program can convert:")
    print("  - Celsius to Fahrenheit")
    print("  - Fahrenheit to Celsius")
    print()

    temp_type = get_temperature_type()

    temp_value = get_temperature_value()

    print()
    line()

    if temp_type == "C":
        result = celsius_to_fahrenheit(temp_value)
        print(f"{temp_value}°C is equal to {result:.2f}°F")
    else:
        result = fahrenheit_to_celsius(temp_value)
        print(f"{temp_value}°F is equal to {result:.2f}°C")

    line()

    slow_print("✅ Conversion complete. Thank you for using this program!")
    print()


if __name__ == "__main__":
    main()