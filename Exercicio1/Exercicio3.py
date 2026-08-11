# Palavra

palavra = input("Digite uma palavra: ")
vogais = 0
temA = False

for letra in palavra:
    print(letra.upper())

    if letra.lower() in "aeiou":
        vogais = vogais + 1

    if letra.lower() == "a":
        temA = True

print("Quantidade de vogais:", vogais)

if tem_a:
    print("Tem letra A")
else:
    print("Não tem letra A")

# Dois números

numero1 = float(input("Digite um número: "))
numero2 = float(input("Digite outro número: "))
print("Adição:", numero1 + numero2)
print("Subtração:", numero1 - numero2)
print("Multiplicação:", numero1 * numero2)
print("Divisão:", numero1 / numero2)
print("Resto da divisão:", numero1 % numero2)
print("Potência:", numero1 ** numero2)
