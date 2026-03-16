try:
    numero=int(input("Digite um número inteiro: "))
    resultado=10/numero
    print("O resultado da divisão é:", resultado)
except ValueError:
    print("Erro: Por favor, digite um número inteiro válido.")
