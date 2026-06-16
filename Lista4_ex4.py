def escreve_e_retorna(texto):
    print(texto)
    return "Ok"

texto_digitado = input("Digite um texto: ")
resultado = escreve_e_retorna(texto_digitado)
print(resultado)