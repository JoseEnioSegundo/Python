
print("=" * 40)
print("          🧮 CALCULADORA PYTHON 🧮          ")
print("=" * 40)
print("Escolha a operação:")
print("  1 ➡ Soma")
print("  2 ➡ Subtração")
print("  3 ➡ Multiplicação")
print("  4 ➡ Divisão")
print("=" * 40)

try:
    opcao = int(input("👉 Digite o número da operação: "))
    num1 = float(input("🔢 Digite o primeiro número: "))
    num2 = float(input("🔢 Digite o segundo número: "))

    if opcao == 1:
        resultado = num1 + num2
        operacao = "soma"
    elif opcao == 2:
        resultado = num1 - num2
        operacao = "subtração"
    elif opcao == 3:
        resultado = num1 * num2
        operacao = "multiplicação"
    elif opcao == 4:
        if num2 == 0:
            print("\n❌ Erro: Divisão por zero não é permitida.")
            exit()
        resultado = num1 / num2
        operacao = "divisão"
    else:
        print("\n❌ Opção inválida! Por favor, escolha de 1 a 4.")
        exit()

    print("\n✅ Resultado:")
    print(f"➡ O resultado da {operacao} entre {num1} e {num2} é: {resultado:.2f}")
    print("=" * 40)

except ValueError:
    print("\n❌ Erro: Insira apenas números válidos.")
