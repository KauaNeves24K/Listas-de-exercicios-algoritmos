ladoA = int(input("Digite três valores: "))
ladoB = int(input())
ladoC = int(input())

if ladoA <= (ladoB + ladoC) and ladoB <= (ladoA + ladoC) and ladoC <= (ladoA +ladoB):
    if ladoA == ladoB and ladoC == ladoB:
        print("É um triângulo equilátero")
    elif ladoA == ladoB or ladoB == ladoC or ladoC == ladoA:
        print("É um triângulo isósceles")
    else:
        print("É um triângulo escaleno")
else:
    print("Não é um triângulo")