


"""
Operadores
"""

print(f"suma: 10 + 9 = {10 + 9}") # suma 
print(f"resta: 10 + 9 = {10 - 9}") # resta
print(f"multiplicacion: 10 * 9 = {10 * 9}") # multiplicacion
print(f"division: 10 / 9 = {10 / 9}") # division
print(f"modulo: 10 % 9 = {10 % 9}") #es el valor que sobra al hacer una division
print(f"exponente: 10 ** 9 = {10 ** 9}") # exponente elevar un numero a una potencia
print(f"division entera: 10 // 9 = {10 // 9}") # division entera


#operadores de comparacion
print(f"igualdad : 10 == 3 {10 == 3}")
print(f"desigualdad : 10 != 3 {10 != 3}")
print(f"mayor que: 10 > 3 {10 > 3}")
print(f"menor que: 10 < 3 {10 < 3}")
print(f"mayor o igual que: 10 >= 3 {10 >= 3}")
print(f"menor o igual que: 10 <= 3 {10 <= 3}")

#operadores
print (f"AND && : 10 + 3 == 13 and 5 - 1 ==4 {(10 + 3 == 13) and (5 - 1 == 4)}")# si las dos condiciones son verdaderas y si una es falsa y una verdadera da falso
print (f"OR  || : 10 + 3 == 13 or 5 - 1 ==4 {(10 + 3 == 13) or (5 - 1 == 4)}") # si alguna de las condiciones es verdadera, si las dos son falsas da falso
print (f"NOT  !: not 10 + 3 == 13 {not(10 + 2 == 13)}") # si la condicion es verdadera la cambia a falsa y si es falsa la cambia a verdadera


#operadores de asignacio
my_number = 14 # asignacion
print (my_number)
my_number += 2 # sumar y asignar
print (my_number)
my_number -= 3 # restar y asignar
print (my_number)
my_number *= 2 # multiplicar y asignar
print (my_number)
my_number /= 2 # dividir y asignar
print (my_number)
my_number %= 2 # modulo y asignar
print (my_number)
my_number **= 2 # exponente y asignar
print (my_number)
my_number //= 2 # division entera y asignar
print (my_number)

# operadores de identidad 
my_new_number = my_number
print (f"my_number is My_number is  my_new_number {my_number is  my_new_number}")
print(f"my_number is My_number is  my_new_number {my_number is not my_new_number}")

#operadores de pertenencia
print (f"'a'in'david' = {'a' in 'david' }")
print (f"'a'not in'david' = {'a' not in 'david' }")

# operadores de bit
a = 10
b = 3
print (f"AND: 10 & 3 = {10 & 3}") # 1010 & 0011 = 0010
print (f"OR: 10 | 3 = {10 | 3}") # 1010 | 0011 = 1011
print (f"XOR: 10 ^ 3 = {10 ^ 3}") # 1010 ^ 0011 = 1001
print (f"NOT: ~10 = {~10}") # NOT cambia el bit de 1 a 0 y viceversa
print (f"desplazamiento a la izquierda: 10 << 3 = {10 << 3}") # desplaza los bits a la izquierda
print (f"desplazamiento a la derecha: 10 >> 3 = {10 >> 3}") # desplaza los bits a la derecha

"""
ESTRUCTURAS DE CONTROL
"""
#condicionales

my_string = "mordevv"
if my_string == "mordev":#if es una condicional principal if
    print("my_string es igual a mordev")
elif my_string == "mordevv":#elif es una condicional adicional else if
    print("my_string es igual a mordevv")
else:#else es una condicional else
    print("my_string es diferente a mordev o mordevv")


#Iterativas

for i in range(1, 11): #range es una funcion que genera un rango de numeros
    print(i)

i = 0 

while i <= 10: #while es una condicional que se ejecuta mientras se da la condicion se ejecuta hasta que la condicion sea falsa
    print(i)
    i += 1  
# manejo de excepciones
try:
    print (10/0)
except: # el bloque try y except es para manejar errores
    print ("se ha producido un error")
finally: # finally sirve para indicar que se va a ejecutar al final sin importar si hubo un error o no
    print ("fin del programa")


"""
ejercicio
"""
# Iniciamos un bucle que va desde el número 10 hasta el 55 (el 56 es el límite y no se incluye)
for numero in range (10, 56):
    # Filtramos: que sea par Y que no sea el 16 Y que no sea múltiplo de 3
    if numero % 2 == 0 and numero != 16 and numero % 3 != 0:
        # Si cumple las tres condiciones anteriores, se imprime en la consola
        print(numero)