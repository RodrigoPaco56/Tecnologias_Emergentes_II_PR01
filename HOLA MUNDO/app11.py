#diccionario -> Almacen a pares de clave-valor
mi_diccionario = {'nombre': 'Juan Pablo', 'edad': 20, 'ciudad': 'El ALto'}
print(mi_diccionario)

#acceder a un valor
print(mi_diccionario['nombre'])
print(mi_diccionario['edad'])
print(mi_diccionario['ciudad'])

#agregar elementos
mi_diccionario['profesion'] = 'ingeniero'
print(mi_diccionario)

#eliminar elementos
del mi_diccionario['ciudad']
print(mi_diccionario)

#obtener las claves del diccionario
print(mi_diccionario.keys())

#obtener los valores del diccionario
print(mi_diccionario.values())

#verificar si una clave esta en el diccionario
if 'edad' in mi_diccionario:
    print("clave encontrada")

#recorrido del diccionario
for clave, valor in mi_diccionario.items():
    print("clave: " + clave + ", valor: " ,valor)

