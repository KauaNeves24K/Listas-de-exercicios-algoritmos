numero = 2
print("Calculando os números primos entre 2 e 20.000...")

while numero <= 20000:
    divisor = 2
    primo = True
    
    while divisor < numero and primo == True:
        if numero % divisor == 0:
            primo = False
        divisor += 1
        
    if primo == True:
        print(numero)
        
    numero += 1