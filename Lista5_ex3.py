def verifica_sinal(valor):
    if valor >= 0:
        return 1
    else:
        return 0

num = int(input("Digite um número: "))
print(verifica_sinal(num))