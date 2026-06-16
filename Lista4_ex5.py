def perfeito(n):
    soma = 0
    i = 1
    
    while i < n:
        if n % i == 0:
            soma = soma + i
        i += 1
        
    if soma == n:
        return 1
    else:
        return 0

num = int(input("Digite um valor: "))
resultado = perfeito(num)
print(resultado)