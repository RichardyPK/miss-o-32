try:
    numero=int(input("Digite um número inteiro: "))
    resultado=10/numero
    print("O resultado da divisão é:", resultado)
except ZeroDivisionError:
    print("Erro: Não é possível dividir por zero.")
except ValueError:
    print("Erro: Por favor, digite um número inteiro válido.")