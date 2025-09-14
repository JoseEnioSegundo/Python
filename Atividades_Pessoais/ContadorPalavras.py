texto = input("Digite a frase pra contar as palavras")  
palavras = texto.split()  
contagem = len(palavras)  
print(f"Número de palavras da frase |{texto}| é : {contagem}")