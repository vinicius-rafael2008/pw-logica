print("maior nota:", max(notas))
print("menor nota:", min(notas))


numeros =[]

for contador in range (10):
    numero = int(input(f"digite o {contador  + 1} numero"))
    numeros .append(numero)

    pares =[]
    impares = []

    for numero in numeros:
        if numero %2 ==0:
            pares.append(numero)
        else:
            impares.append(numero)

print("/nlista original", numeros)
print("/nnumeros pares",pares)
print("/nnumeros impares",impares)
print("/nquantidade de pares", len(pares))
print("/nquantidade de impares", len(impares))
          