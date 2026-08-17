# Calculadora por Alonso para python, creada con nvim/lazyvim para aprender varios comandos
def sumar():
    var1 = int(input("Ingresa el primer numero a sumar: "))
    var2 = int(input("Ingresa el segundo numero a sumar: "))
    print()
    print("El resultado es: ", var1 + var2)


def restar():
    var1 = int(input("Ingresa el primer numero a restar: "))
    var2 = int(input("Ingresa el segundo numero a restar: "))
    print()
    print("El resultado es: ", var1 - var2)


def multiplicar():
    var1 = int(input("Ingresa el primer numero a multiplicar: "))
    var2 = int(input("Ingresa el segundo numero a multiplicar: "))
    print()
    print("El resultado es: ", var1 * var2)


def dividir():
    var1 = int(input("Ingresa el primer numero a dividir: "))
    var2 = int(input("Ingresa el segundo numero a dividir: "))
    print()
    print("El resultado es: ", var1 / var2)


def potencias():
    var1 = int(input("Ingresa el primer numero a potenciar: "))
    var2 = int(input("Ingresa el segundo numero a potenciar: "))
    print()
    print("El resultado es: ", var1**var2)


while True:
    print()
    print("1 - Sumar")
    print("2 - Restar")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Potencias")
    print("6 - Salir del sistema")
    try:
        print()
        op = int(input("Ingresar opcion para calcular: "))
        print()
        match op:
            case 1:
                sumar()
            case 2:
                restar()
            case 3:
                multiplicar()
            case 4:
                dividir()
            case 5:
                potencias()
            case _:
                print("saliendo del sistema")
                break
    except:
        print()
        print("saliendo del sistema")
        break
