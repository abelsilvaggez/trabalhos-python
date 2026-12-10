soma = 0

for i in range(1, 11):
    soma = soma + i

print("A soma dos 10 primeiros numeros e:", soma)

soma = 0

for i in range(1, 11):
    soma = soma + i

media = soma / 10

print("A soma e:", soma)
print("A media e:", media)

soma = 0

inicio = int(input("Introduza o valor inicial: "))
fim = int(input("Introduza o valor final: "))

for i in range(inicio, fim + 1):
    soma = soma + i

print("A soma dos numeros e:", soma)
