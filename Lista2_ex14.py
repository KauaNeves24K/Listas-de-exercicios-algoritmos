n1 = int(input("Digite suas três notas (0-10): "))
n2 = int(input())
n3 = int(input())

media = (n1 + n2 + n3) / 3

if media >= 0 and media < 5:
    print(f"Sua media é {media} = E")
elif media >= 5 and media < 6:
    print(f"Sua media é {media} = D")
elif media >= 6 and media < 7:
    print(f"Sua media é {media} = C")
elif media >= 7 and media < 8:
    print(f"Sua media é {media} = B")
elif media >= 8 and media <= 10:
    print(f"Sua media é {media} = A")
else:
    print("Os dados inseridos estão fora do padrão")