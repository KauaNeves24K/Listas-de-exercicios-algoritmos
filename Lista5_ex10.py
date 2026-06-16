soma_pos = 0
qtd_pos = 0
soma_neg = 0
qtd_neg = 0
i = 1

while i <= 100:
    num = int(input(f"Digite o {i}º número: "))
    if num > 0:
        soma_pos = soma_pos + num
        qtd_pos += 1
    elif num < 0:
        soma_neg = soma_neg + num
        qtd_neg += 1
    i += 1

media_pos = 0
if qtd_pos > 0:
    media_pos = soma_pos / qtd_pos

media_neg = 0
if qtd_neg > 0:
    media_neg = soma_neg / qtd_neg

diferenca = qtd_pos - qtd_neg

print(f"Soma dos positivos: {soma_pos}")
print(f"Quantidade de negativos: {qtd_neg}")
print(f"Média dos positivos: {media_pos}")
print(f"Média dos negativos: {media_neg}")
print(f"Diferença (positivos - negativos): {diferenca}")