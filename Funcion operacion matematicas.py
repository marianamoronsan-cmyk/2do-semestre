def sumar(a, b):

    return a + b

def restar(a, b):

    return a - b

def multiplicar(a, b):

    return a * b

def dividir(a, b):

    return a / b

def calculadora():

    print("Selecciona la operación:")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    opcion = input("Ingresa el número de la opcion que deseas: ")

    num1 = float(input("Ingresa el primer número: "))
    num2 = float(input("Ingresa el segundo número: "))

    if opcion == '1':

        print(num1, "+", num2, "=", sumar(num1, num2))
    
    elif opcion == '2':
        print(num1, "-", num2, "=", restar(num1, num2))
    
    elif opcion == '3':
        print(num1, "*", num2, "=", multiplicar(num1, num2))

    elif opcion == '4':
        print(num1, "/", num2, "=", dividir(num1, num2))

    else:
        print("opcion invalida")
    
calculadora()

