n1 = int(input("Digite suas três notas (0-10): "))
n2 = int(input())
n3 = int(input())

media = (n1 + n2 + n3) / 3

if media >= 0 and media < 3:
    print(f"Reprovado")
elif media >= 3 and media < 7:
    notaexame = 12 - media
    print("Exame")
    print(f"Nota mínima necessária no exame: {notaexame}")
elif media >= 7 and media <= 10:
    print(f"Aprovado")
else:
    print("Os dados inseridos estão fora do padrão")