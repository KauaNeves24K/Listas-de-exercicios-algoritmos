carrinho = []
preco = 0

while preco >= 0:
    preco = float(input("Digite o preço do produto (valor negativo para parar): "))
    if preco >= 0:
        carrinho.append(preco)

valor_bruto = 0
qtd_itens = len(carrinho)
i = 0

while i < qtd_itens:
    valor_bruto = valor_bruto + carrinho[i]
    i += 1

desconto = 0
if qtd_itens > 10:
    desconto = valor_bruto * 0.05

valor_final = valor_bruto - desconto

print(f"Quantidade de itens: {qtd_itens}")
print(f"Valor bruto: R$ {valor_bruto}")
print(f"Desconto: R$ {desconto}")
print(f"Valor final a pagar: R$ {valor_final}")