# Programa do nome

nome = input("Digite o seu nome: ")
print("Nome com todas as letras maíusculas: ", nome.upper())
print("Nome com todas as letras minúsculas: ", nome.lower())
print("Quantidade de letras: ", len(nome))
nomeNovo = nome.split()
nomeNovo[-1] = "do Inatel"
print("Nome modificado: ", " ".join(nomeNovo))

# Programa Tabuada

numero = int(input("Digite o número da tabuada: "))
comeco = int(input("Digite o começo do intervalo: "))
final = int(input("Digite o final do intervalo: "))
for i in range(comeco, final + 1):
    print(numero, "x", i, "=", numero * i)

# Sexo

sexo = input("Digite seu sexo M ou F: ").upper()
while sexo != "M" and sexo != "F":
    print("Opção inválida!")
    sexo = input("Digite seu sexo M ou F: ").upper()
if sexo == "M":
    print("Homem.")
else:
    print("Mulher.")
