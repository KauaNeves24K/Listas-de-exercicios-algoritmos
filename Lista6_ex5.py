A = []
B = []

i = 1
while i <= 6:
    val = float(input(f"Valor da Lista A {i}: "))
    A.append(val)
    i += 1

i = 1
while i <= 6:
    val = float(input(f"Valor da Lista B {i}: "))
    B.append(val)
    i += 1

i = 0
while i < 6:
    A[i] = A[i] + B[i]
    i += 1

print(f"Nova lista A somada: {A}")