import random
import string

#string.ascii_letters: fornece todas as letras maiúsculas e minúsculas do alfabeto (a-z e A-Z).
#string.digits: fornece os números de 0 a 9 (0-9).
#string.punctuation: fornece caracteres especiais (como !, @, #, $, etc.).


def gerar_senha(tamanho):
    
    caracteres = string.ascii_letters + string.digits + string.punctuation

    
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))

    return senha


tamanho = int(input("Digite o tamanho da senha que voce deseja : "))
senha_gerada = gerar_senha(tamanho)
print("Senha gerada:", senha_gerada)