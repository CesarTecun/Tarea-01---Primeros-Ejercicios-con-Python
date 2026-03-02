inicio = input("Ingrese nmeros separados por comas: ")
lista = inicio.split(",")
lista = [int(numero.strip())for numero in lista]

tupla = tuple(lista)

print("Lista == ", lista)
print("Tupla == ", tupla)