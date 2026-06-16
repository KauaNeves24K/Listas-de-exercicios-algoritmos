def ordena_tres(a, b, c):
    if a > b:
        temp = a
        a = b
        b = temp
    if a > c:
        temp = a
        a = c
        c = temp
    if b > c:
        temp = b
        b = c
        c = temp
    print(f"Ordem crescente: {a}, {b}, {c}")

n1 = int(input("Valor 1: "))
n2 = int(input("Valor 2: "))
n3 = int(input("Valor 3: "))
ordena_tres(n1, n2, n3)