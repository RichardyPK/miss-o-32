nomes = []

for i in range(5):
    nome = input(f"Digite o {i+1}º nome: ")
    nomes.append(nome)

print("\nLista de nomes:", nomes)

try:
    indice = int(input("Digite o índice que deseja acessar: "))
    print("Nome encontrado:", nomes[indice])

except IndexError:
    print("Erro: índice não existe na lista.")

except ValueError:
    print("Erro: você deve digitar um número inteiro.")