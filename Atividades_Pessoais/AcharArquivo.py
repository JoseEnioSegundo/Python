import os

if os.path.exists('dados_clientes.xlsx'): #coloque o arquivo que voce deseja saber se esta no seu computador
    print("Arquivo encontrado")
else:
    print("Arquivo não encontrado")
