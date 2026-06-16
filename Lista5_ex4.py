def verifica_par(valor):
    if valor % 2 == 0:
        return 1
    else:
        return 0

num = int(input("Digite um número: "))
print(verifica_par(num))