print("calculadora")

num1 = int(input("Ingrese el primer numero: "))

num2 = int(input("Ingrese el segundo numero: "))

opcion = ""

while True:

 print("MENU")
 print("===========")
 print("1. Calcular si el numero es mayor o menor")
 print("2. suma de 2 numero")
 print("3. la multiplicacion de 2 numeros")
 print("4. la division de 2 numeros")
 print("5. calcular la potencia de los numeros, siendo el primero la base y el segundo el exponente")
 print("6. salir")
 
 
 opcion = int(input("Seleccione una opccion"))
 

 if opcion == 1:
        if num1 > num2:
          print("Entoces el numero",num1, "es mayor que",num2)
        else: 
           print("Entoces el numero",num2, "es mayor que",num1)
    

 if opcion == 2:
     print("la suma es igual a", num1 + num2) 

 if opcion == 3:
     print("la multiplicacion es", num1 * num2)        

 if opcion == 4:
     print("la division es", num1 / num2)

 if opcion == 5:
     print("la potecia es", num1 ** num2 )      
 if opcion == 6:
      break        



    

