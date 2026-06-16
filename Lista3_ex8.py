n = int(input("Digite um número: "))
pares = 0
impares = 0
n2 = n
i = 0

while n2 >= i:
    if n % 2 == 0:
        pares = pares + n
        impares = impares + (n-1)
        n = n-2
    else:
        pares = pares + (n-1)
        impares = impares + n
        n = n-2
    i += 1
print(impares)
print(pares)