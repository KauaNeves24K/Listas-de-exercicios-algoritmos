votos = [1, 2, 3, 2, 2, 1, 3, 3, 3, 2, 1, 2, 3, 2, 1, 3, 3, 2, 2, 1]
ruim = 0
bom = 0
excelente = 0
i = 0

while i < len(votos):
    if votos[i] == 1:
        ruim += 1
    elif votos[i] == 2:
        bom += 1
    elif votos[i] == 3:
        excelente += 1
    i += 1

total_votos = len(votos)
perc_ruim = (ruim / total_votos) * 100
perc_bom = (bom / total_votos) * 100
perc_excelente = (excelente / total_votos) * 100

print(f"Ruim: {ruim} votos ({perc_ruim}%)")
print(f"Bom: {bom} votos ({perc_bom}%)")
print(f"Excelente: {excelente} votos ({perc_excelente}%)")

if ruim > bom and ruim > excelente:
    print("A avaliação vencedora foi: Ruim")
elif bom > ruim and bom > excelente:
    print("A avaliação vencedora foi: Bom")
else:
    print("A avaliação vencedora foi: Excelente")