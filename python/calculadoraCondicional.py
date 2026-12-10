print (" • ꧁༒☬ mi calculadora pro :3 ☬༒꧂ ")


while True:
    print("")
    print("¿Que operación deseas realizar?")
    print("1.suma")
    print("2.resta")
    print("3.multiplicación")
    print("4.división")
    print("5.potencia")
    print("6.radiación")
    print("7.salir")
    print("-------------------------------")

    opción = input("Elige una opción: ")

    if opción == "1": 
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("El resultado de la suma es;", num1 + num2)
    elif opción == "2":
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print ("El resultado de la resta es:",num1 - num2)
    elif opción == "3": 
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)   
        print("El resultado de la multiplicación es;", num1 * num2) 
    elif opción == "4":
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("El resultado de la division es;", num1/num2)  
    elif opción == "5":
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("El resultado de la potencia es;", num1**num2)
    elif opción == "6":
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print ("El resultado de radiación es :",num1**(1/num2))
    elif opción == "7": 
        print("Gracias por usar la calculadora :3") 
        break


    else:
        print("opción incorrecta.Intenta nuevamente.")

print("˚₊‧꒰ა 『hasta pronto bye,bye.』 ໒꒱‧₊˚")  


