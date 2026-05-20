# -*- coding: utf-8 -*-

# ==========================================
# 1. DEFINIÇÃO DAS FUNÇÕES (Sempre no topo)
# ==========================================

def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def divisao(a, b):
    if b == 0:
        return "Erro: Divisão por zero!"
    else:
        return a / b

def multiplicacao(a, b):
    return a * b

def exponent(a, b):
    return a ** b


# ==========================================
# 2. MENU PRINCIPAL E LOOP DE EXECUÇÃO
# ==========================================

while True:
    print("\n===== Calculadora =====")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Divisão")
    print("4 - Multiplicação")
    print("5 - Exponenciação")
    print("0 - Sair")
    
    opcao = int(input("Escolha a operação desejada: "))
    
    if opcao == 0:
        print("Saindo da calculadora... Até mais!")
        break
        
    if opcao not in [1, 2, 3, 4, 5]:
        print("Opção inválida! Tente novamente.")
        continue

    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    if opcao == 1:
        resultado = soma(num1, num2)
        print(f"Resultado: {num1} + {num2} = {resultado}")
    elif opcao == 2:
        resultado = subtracao(num1, num2)
        print(f"Resultado: {num1} - {num2} = {resultado}")
    elif opcao == 3:
        resultado = divisao(num1, num2)
        print(f"Resultado: {resultado}")
    elif opcao == 4:
        resultado = multiplicacao(num1, num2)
        print(f"Resultado: {num1} * {num2} = {resultado}")
    elif opcao == 5:
        resultado = exponent(num1, num2)
        print(f"Resultado: {num1} elevado a {num2} = {resultado}")