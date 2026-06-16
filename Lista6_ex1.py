lista = []
pares = []
impares = []
i = 1

while i <= 6:
    num = int(input(f"Digite o {i}º número: "))
    lista.append(num)
    i += 1

i = 0
while i < 6:
    if lista[i] % 2 == 0:
        pares.append(lista[i])
    else:
        impares.append(lista[i])
    i += 1

print(f"Quantidade de pares: {len(pares)}")
print(f"Números pares: {pares}")
print(f"Quantidade de ímpares: {len(impares)}")
print(f"Números ímpares: {impares}")