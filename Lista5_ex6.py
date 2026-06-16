def formata_tempo(segundos_totais):
    horas = segundos_totais // 3600
    resto = segundos_totais % 3600
    minutos = resto // 60
    segundos = resto % 60
    print(f"{horas} horas, {minutos} minutos e {segundos} segundos")

tempo = int(input("Duração em segundos: "))
formata_tempo(tempo)