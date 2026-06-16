nomes = []
medias = []
soma = 0
i = 1

while i <= 5:
    nome = input(f"Nome do {i}º aluno: ")
    nota = float(input(f"Média do {i}º aluno: "))
    nomes.append(nome)
    medias.append(nota)
    soma = soma + nota
    i += 1

media_geral = soma / 5
acima_media = 0

i = 0
while i < 5:
    print(f"Aluno: {nomes[i]} - Nota: {medias[i]}")
    if medias[i] > media_geral:
        acima_media += 1
    i += 1

print(f"Média geral da turma: {media_geral}")
print(f"Alunos acima da média geral: {acima_media}")