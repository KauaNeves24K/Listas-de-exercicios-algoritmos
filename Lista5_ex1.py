def celsius_fahrenheit(graus):
    resultado = 100
    return 0

def metros_cm(metros):
    return 0

i = -1

while i != 0:
    i = int(input("Informe a opção desejada: 0 - Sair, 1 - Converter graus, 2 - Metros: "))
    if i == 0:
        break
    if i == 1:
        graus = float(input("Informe os graus a serem convertidos"))
        celsius_fahrenheit(graus)
    elif i == 2:
        metros = float(input("Informe os metros a serem convertidos"))
        metros_cm(metros)
    else:
        print("Opção inválida, tente novamente")