movimentacoes = []
valor = 1

while valor != 0:
    valor = float(input("Digite o valor (positivo para venda, negativo para despesa, 0 para parar): "))
    if valor != 0:
        movimentacoes.append(valor)

total_arrecadado = 0
total_gasto = 0
i = 0

while i < len(movimentacoes):
    if movimentacoes[i] > 0:
        total_arrecadado = total_arrecadado + movimentacoes[i]
    else:
        total_gasto = total_gasto + movimentacoes[i]
    i += 1

saldo_final = total_arrecadado + total_gasto

print(f"Total arrecadado: R$ {total_arrecadado}")
print(f"Total gasto: R$ {total_gasto}")
print(f"Saldo final: R$ {saldo_final}")

if saldo_final > 0:
    print("Lucro")
elif saldo_final < 0:
    print("Prejuízo")