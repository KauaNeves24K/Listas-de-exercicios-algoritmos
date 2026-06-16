soma = 0
qtd = 0
maior = 0
menor = 0
continuar = 1

while continuar != 0:
    num = int(input("Digite um número: "))
    
    if qtd == 0:
        maior = num
        menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
            
    soma = soma + num
    qtd += 1
    
    continuar = int(input("Continuar? (1-Sim, 0-Não): "))

if qtd > 0:
    media = soma / qtd
    print(f"Média: {media}")
    print(f"Maior: {maior}")
    print(f"Menor: {menor}")