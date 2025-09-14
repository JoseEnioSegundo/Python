def imprimir_resultado(valor, unidade):
    """Função para imprimir o resultado formatado."""
    print("-" * 30)
    print(f"O resultado é {valor:.2f}{unidade}")
    print("-" * 30)

def converter_temperatura(conversao, temperatura):
    """Função para converter a temperatura conforme a opção escolhida."""
    if conversao == 1:  # Celsius para Fahrenheit
        return (temperatura * 9 / 5) + 32, "°F"
    
    elif conversao == 2:  # Fahrenheit para Celsius
        return (temperatura - 32) * 5 / 9, "°C"
    
    elif conversao == 3:  # Fahrenheit para Kelvin
        return (temperatura - 32) * 5 / 9 + 273.15, "K"
    
    elif conversao == 4:  # Celsius para Kelvin
        return temperatura + 273.15, "K"
    
    elif conversao == 5:  # Kelvin para Celsius
        return temperatura - 273.15, "°C"
    
    elif conversao == 6:  # Kelvin para Fahrenheit
        return (temperatura - 273.15) * 9 / 5 + 32, "°F"
    
    else:
        print("Opção inválida!")
        return None, None

print("Escolha uma opção de conversão de temperatura:")
print("1 - Celsius para Fahrenheit")
print("2 - Fahrenheit para Celsius")
print("3 - Fahrenheit para Kelvin")
print("4 - Celsius para Kelvin")
print("5 - Kelvin para Celsius")
print("6 - Kelvin para Fahrenheit")
try:
    converter = int(input("Digite o número da opção desejada: "))
    temperatura = float(input("Digite a temperatura: "))

    
    resultado, unidade = converter_temperatura(converter, temperatura)
    
    if resultado is not None:
        imprimir_resultado(resultado, unidade)
except ValueError:
    print("Por favor, insira um número válido para a temperatura e a opção.")