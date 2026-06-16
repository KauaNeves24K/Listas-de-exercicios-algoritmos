funcionarios = ['Ana', 'Bruno', 'Carlos', 'Diana']
salarios = [1500.0, 3200.0, 1800.0, 4500.0]
i = 0

while i < len(salarios):
    if salarios[i] <= 2000.00:
        salarios[i] = salarios[i] + (salarios[i] * 0.15)
    else:
        salarios[i] = salarios[i] + (salarios[i] * 0.10)
    i += 1

i = 0
while i < len(funcionarios):
    print(f"Nome: {funcionarios[i]} - Novo Salário: R$ {salarios[i]}")
    i += 1