#Após comprar vários sítios adjacentes na região do oeste catarinense, a família Estrela 
# construiu uma única estrada que passa por todos os sítios em sequência. O primeiro sítio da 
# sequência foi batizado de Estrela 1, o segundo de Estrela 2, e assim por diante. 
# Porém, o irmão que vive em Estrela 1 acabou enlouquecendo e resolveu fazer uma Jornada nas 
# Estrelas para roubar carneiros das propriedades de seus irmãos. Mas ele está definitivamente 
# pirado. Quando passa pelo sítio Estrela i, ele rouba apenas um carneiro daquele sítio 
# (se o sítio tem algum) e segue ou para Estrela i + 1 ou para Estrela i - 1, dependendo se o 
# número de carneiros em Estrela i era, respectivamente, ímpar ou par. 
# Se não existe a Estrela para a qual ele deseja seguir, ele interrompe sua jornada. 
# O irmão louco começa sua Jornada em Estrela 1, roubando um carneiro do seu próprio sítio.

# Lê o número de sítios
n = int(input(" Numero de sítios: "))

# Lê a quantidade de carneiros em cada sítio
carneiros = list(map(int, input("Quantidade de carneiros em cada sítio: ").split()))

# Variáveis de controle
posicao = 0
roubados = 0
visitados = [False] * n  # Marca quais Estrelas foram atacadas

while 0 <= posicao < n:
    if carneiros[posicao] > 0:
        # Marca o sítio como atacado
        if not visitados[posicao]:
            visitados[posicao] = True

        # Rouba um carneiro
        carneiros[posicao] -= 1
        roubados += 1

        # Decide o próximo movimento
        if carneiros[posicao] % 2 == 0:
            posicao += 1  # Par → vai para a direita
        else:
            posicao -= 1  # Ímpar → vai para a esquerda
    else:
        # Sítio vazio: encerra
        break

# Número de estrelas atacadas
estrelas_atacadas = sum(visitados)

# Carneiros não roubados
carneiros_restantes = sum(carneiros)

# Imprime o resultado
print(estrelas_atacadas, carneiros_restantes)


