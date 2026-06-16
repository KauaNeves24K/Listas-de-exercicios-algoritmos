A = []
i = 1

while i <= 8:
    num = int(input(f"Digite o {i}º valor: "))
    A.append(num)
    i += 1

maior = A[0]
i = 1
while i < 8:
    if A[i] > maior:
        maior = A[i]
    i += 1

print(f"O maior valor da lista é {maior}")