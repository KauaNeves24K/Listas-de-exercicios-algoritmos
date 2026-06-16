i = 1
valor = []
vm = 0

while i < 6:
    valordig = int(input(f"Digite {i}º número: "))
    valor.append(valordig)
    i += 1
    
if valor[0] > 100:
    vm += 1

if valor[1] > 100:
    vm += 1
        
if valor[2] > 100:
    vm += 1

if valor[3] > 100:
    vm += 1
        
if valor[4] > 100:
    vm += 1

print(f"Foram digitados {vm} número(s) maiores que 100")