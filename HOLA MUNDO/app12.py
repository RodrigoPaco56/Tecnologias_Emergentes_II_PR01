#funciones
def saludar():
    print("Hola, bienvenido al curso de Python")

#funcion con parametros
def saludo(nombre):
    print("Hola " + nombre + ", bienvenido a clases")

#funcion que devuelve valores
def suma(a,b):
    return a+b

#establecer valores por defecto para los parametros de una funcion
def bienvenida(nombre="estudiante"):
    print("Bienvenido ", nombre)

#funcion con argumentos variables
def sumador(*args):
    return sum(args)
#llamado a la funcion
saludar()
saludo("Juan Pablo")
saludo("Ricardo Tapia")

resultado = suma(10,20)
print("El resultado de la suma es: ", resultado)

bienvenida()
bienvenida("Maria")

print(sumador(1,2,3,4,5))
print(sumador(4,5,6))