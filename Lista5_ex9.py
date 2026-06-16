soma_sal_2f = 0
qtd_2f = 0
soma_sal_0f = 0
qtd_0f = 0
soma_sal_1f = 0
qtd_1f = 0
soma_geral = 0
qtd_geral = 0
continuar = 1

while continuar != 0:
    nome = input("Nome: ")
    salario = float(input("Salário: "))
    filhos = int(input("Número de filhos: "))

    soma_geral = soma_geral + salario
    qtd_geral += 1

    if filhos == 2:
        soma_sal_2f = soma_sal_2f + salario
        qtd_2f += 1
    elif filhos == 0:
        soma_sal_0f = soma_sal_0f + salario
        qtd_0f += 1
    elif filhos == 1:
        soma_sal_1f = soma_sal_1f + salario
        qtd_1f += 1
        
    continuar = int(input("Continuar? (1-Sim, 0-Não): "))

media_2 = 0
if qtd_2f > 0: media_2 = soma_sal_2f / qtd_2f

media_0 = 0
if qtd_0f > 0: media_0 = soma_sal_0f / qtd_0f

media_1 = 0
if qtd_1f > 0: media_1 = soma_sal_1f / qtd_1f

media_geral = 0
if qtd_geral > 0: media_geral = soma_geral / qtd_geral

print(f"Média salário 2 filhos: {media_2}")
print(f"Média salário sem filhos: {media_0}")

if media_1 > media_2:
    print("Maior média: 1 filho")
elif media_2 > media_1:
    print("Maior média: 2 filhos")
else:
    print("Médias de 1 e 2 filhos iguais")

print(f"Média salarial geral: {media_geral}")