def depositar(saldo, valor):
    if valor < 0:
        print("Valor inválido.")
        return saldo
    return saldo + valor

def sacar(saldo, valor):
    if valor < 0:
        print("Valor inválido.")
        return saldo
    if valor > saldo:
        print("Erro: Saldo insuficiente.")
        return saldo
    return saldo - valor

saldo_atual = 0.0
op = -1

while op != 0:
    op = int(input("0 - Sair | 1 - Ver Saldo | 2 - Depositar | 3 - Sacar: "))
    
    if op == 0:
        break
    elif op == 1:
        print(f"Saldo: R$ {saldo_atual}")
    elif op == 2:
        valor_dep = float(input("Valor do depósito: "))
        saldo_atual = depositar(saldo_atual, valor_dep)
    elif op == 3:
        valor_saq = float(input("Valor do saque: "))
        saldo_atual = sacar(saldo_atual, valor_saq)
    else:
        print("Opção inválida.")