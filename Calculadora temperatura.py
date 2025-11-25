def celsius_a_fahrenheit(celsius):

    return (celsius * 9/5) + 32

def celsius_a_kelvin(celsius):

    return celsius + 273.15

def fahrenheit_a_celsius(fahrenheit):

    return (fahrenheit - 32) * 5/9

def fahrenheit_a_kelvin(fahrenheit):

    celsius = fahrenheit_a_celsius(fahrenheit)

    return celsius_a_kelvin(celsius)

def kelvin_a_celsius(kelvin):

    return kelvin - 273.15

def kelvin_a_fahrenheit(kelvin):

    celsius = kelvin_a_celsius(kelvin)

    return celsius_a_fahrenheit(celsius)

def calculadora_temperatura():

    while True:

        print("\nBienvenido a nuestra calculadora de Temperatura")

        print("1. Celsius a Fahrenheit")

        print("2. Celsius a Kelvin")

        print("3. Fahrenheit a Celsius")

        print("4. Fahrenheit a Kelvin")

        print("5. Kelvin a Celsius")

        print("6. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == '6':

            print("¡Su conversión ha finalizado!")

            break  
        try:

            opcion = int(opcion)  

            if 1 <= opcion <= 5:

                temperatura = float(input("Ingresa la temperatura a convertir: "))

                if opcion == 1:

                    resultado = celsius_a_fahrenheit(temperatura)

                    print(f"{temperatura}°C es igual a {resultado}°F")

                elif opcion == 2:

                    resultado = celsius_a_kelvin(temperatura)

                    print(f"{temperatura}°C es igual a {resultado}°K")

                elif opcion == 3:

                    resultado = fahrenheit_a_celsius(temperatura)

                    print(f"{temperatura}°F es igual a {resultado}°C")

                elif opcion == 4:

                    resultado = fahrenheit_a_kelvin(temperatura)

                    print(f"{temperatura}°F es igual a {resultado}°K")

                elif opcion == 5:

                    resultado = kelvin_a_celsius(temperatura)

                    print(f"{temperatura}°K es igual a {resultado}°C")

            else:

                print("Opción inválida. Por favor, selecciona una opción del 1 al 6.")

        except ValueError:

            print("Entrada inválida. Por favor, ingresa un número.")

calculadora_temperatura()

