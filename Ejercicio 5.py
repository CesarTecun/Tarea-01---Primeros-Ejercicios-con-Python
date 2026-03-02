palabras = input("Ingres una palabra mayor a 7 caracteres: ")

longitud = len(palabras)
mitad = longitud // 2

resultado = palabras[mitad-1:mitad+2]

print("Resulado:", resultado)