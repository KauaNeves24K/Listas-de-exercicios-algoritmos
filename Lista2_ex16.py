tipo = int(input("Informe o tipo do bilhete (1 para unitário, 2 para duplo e 3 para 10 viagens): "))
valorpago = float(input("Informe o valor pago pelo passageiro: "))

if tipo == 1:
    preco = 1.30
elif tipo == 2:
    preco = 2.60
else:
    preco = 12

if valorpago < preco:
    print("O valor pago não é suficiente para comprar este bilhete.")
else:
    quantidade = int(valorpago / preco)
    troco = valorpago - (quantidade * preco)
    
    print(f"Quantidade de bilhetes possiveis: {quantidade}")
    print(f"Troco que o passageiro deve receber: R$ {troco}")