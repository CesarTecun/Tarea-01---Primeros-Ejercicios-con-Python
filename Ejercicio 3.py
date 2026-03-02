#Script que imprima del 1 al 100 divisibles por 7
for i in range(1, 101): #rango de 1  y temrina en 100 con un contador que empieza en 1
    if i % 7 == 0: #contador vale ahora 1,2,3,4.... divide i / 7 y devuelve solo residuo con %
        print(i) #imprime contador
