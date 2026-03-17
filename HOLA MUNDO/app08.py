#metodos de listas
numeros = [1, 2, 3, 4, 5]
#adicionar elementos a la lista
numeros.append(6)
print(numeros)

numeros.insert(0, -1)
print(numeros)

numeros.insert(1,0)
print(numeros)

#eliminar elementos de la lista
numeros.remove(3)
print(numeros)

#elimina el contrenido de la lista
numeros.clear()
print(numeros)

#verificar si un elemento esta en la lista
print(4 in numeros)

#tamano de la lista
print(len(numeros))

