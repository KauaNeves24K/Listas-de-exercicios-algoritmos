lista = []
mult2 = []
mult3 = []
i = 1

while i <= 8:
    num = int(input(f"Digite o {i}º número: "))
    lista.append(num)
    i += 1

i = 0
while i < 8:
    if lista[i] % 2 == 0:
        mult2.append(lista[i])
    if lista[i] % 3 == 0:
        mult3.append(lista[i])
    i += 1

print(f"Múltiplos de dois: {mult2}")
print(f"Múltiplos de três: {mult3}")