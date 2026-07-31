# Preço da Passagem

distancia = float(input("Digite a distância da viagem em Km: "))
if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45
print("O preço da passagem é: R$", preco)

# Numeros

numero = int(input("Digite um número entre 1000 e 9999: "))
unidade = numero % 10
dezena = (numero // 10) % 10
centena = (numero // 100) % 10
milhar = numero // 1000
print("Unidade:", unidade)
print("Dezena:", dezena)
print("Centena:", centena)
print("Milhar:", milhar)

# Numero Decimal

import math

numero = float(input("Digite um número decimal: "))
print("Raiz quadrada:", math.sqrt(numero))
print("Teto:", math.ceil(numero))
print("Chão:", math.floor(numero))
print("Parte inteira:", int(numero))
