#JO KEN PO

import random
from time import sleep
lista = ["pedra", "papel", "tesoura"]
palavra_sorteada = random.choice(lista)
print("-="*20) 
print("BEM VINDO AO JOGO DE PEDRA PAPEL TESOURA!!")
vez = input("Digite sua escolha! ")
print("JO")
sleep(0.5)
print("KEN")
sleep(0.5)
print("PO")
sleep(0.5)
if palavra_sorteada == vez:
    print("-="*20) 
    print("Deu empate!!")
    print(f"Eu escolhi {palavra_sorteada}")
    print(f"E você escolheu {vez}")
    print("-="*20) 
elif palavra_sorteada == "pedra" and vez == "papel":
    print("-="*20) 
    print("Parabéns!! Você ganhou. ")
    print(f"Eu escolhi {palavra_sorteada}")
    print(f"E você escolheu {vez}")
    print("-="*20) 
elif palavra_sorteada == "papel" and vez == "pedra":
    print("-="*20) 
    print("Você perdeu!! HAHAHA")
    print(f"Eu escolhi {palavra_sorteada}")
    print(f"E você escolheu {vez}")
    print("-="*20) 
elif palavra_sorteada == "tesoura" and vez == "pedra": 
    print("-="*20) 
    print("Parabéns!! Você ganhou. ")
    print(f"Eu escolhi {palavra_sorteada}")
    print(f"E você escolheu {vez}")
    print("-="*20) 
elif palavra_sorteada == "pedra" and vez == "tesoura":
    print("-="*20) 
    print("Você perdeu!! HAHAHA")
    print(f"Eu escolhi {palavra_sorteada}")
    print(f"E você escolheu {vez}")
    print("-="*20) 
elif palavra_sorteada == "tesoura" and vez == "papel":
    print("-="*20) 
    print("Você perdeu!! HAHAHA")
    print(f"Eu escolhi {palavra_sorteada}")
    print(f"E você escolheu {vez}")
    print("-="*20) 
elif palavra_sorteada == "papel" and vez == "tesoura":
    print("-="*20) 
    print("Parabéns!! Você ganhou. ")
    print(f"Eu escolhi {palavra_sorteada}")
    print(f"E você escolheu {vez}")
    print("-="*20) 