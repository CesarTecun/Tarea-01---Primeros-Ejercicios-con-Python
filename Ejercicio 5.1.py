lista = eval(input("Ingrese una lista de tamaño par: "))

mitad = len(lista) // 2

lista1 = lista[:mitad]
lista2 = lista[mitad:]

print("primeros:", lista1)
print("segundos:", lista2)