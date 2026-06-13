def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def celsius_to_kelvin(c):
    return c + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

while True:
    print("\n===== Temperature Converter =====")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        c = float(input("Enter temperature in Celsius: "))
        print(f"Fahrenheit: {celsius_to_fahrenheit(c):.2f}")

    elif choice == '2':
        f = float(input("Enter temperature in Fahrenheit: "))
        print(f"Celsius: {fahrenheit_to_celsius(f):.2f}")

    elif choice == '3':
        c = float(input("Enter temperature in Celsius: "))
        print(f"Kelvin: {celsius_to_kelvin(c):.2f}")

    elif choice == '4':
        k = float(input("Enter temperature in Kelvin: "))
        print(f"Celsius: {kelvin_to_celsius(k):.2f}")

    elif choice == '5':
        print("Thank you for using Temperature Converter!")
        break

    else:
        print("Invalid Choice!")