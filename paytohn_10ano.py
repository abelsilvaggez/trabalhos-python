import msvcrt # permite ler uma tecla sem premor ENTER
import os
os.system("cls") # limpar o ecrã

# leitura e conversão
nome =input("nome do aluno")
numero = int(input("Número do aluno:"))
idade_texto = input("Idade:")
idade = int(idade_texto)
turma = input("turma:")
altura = float(input("altura: (use ponto decimal):"))
peso = float(input("peso:"))
inscrito = input("Aluno iNscrito (S/N):") =="S"
classificacao = float(input("classificação"))

#indetificação dos tipos de dados
print("\n========== TIPOS DE DADOS==========")

print(f"nome: {type(name)}")
print(f"número:{type/numero}")
print(f"idade:{type(idade)}")
print(f"Turma: {type(turma)}")
print(f"Altura: {type(altura)}")
print(f"Peso: {type(peso)}")
print(f"Incrito: {type(inscrito)}")
print(f"Classificação: {type(classificacao)}")

print("\nPrima qualquer tecla para terminar...")
s = msvcrt.getch()

#apresentação dos dados utilizando f-strings
print("\n========= FICHA DO ALUNO ==========")

print(f"Nome: {nome}")
print("Número", numero)
print(f"Número: {numero}")
print(f"Idade: {idade} anos")
print(f"Turma: {turma}")
print(f"Altura: {altura:.2f} m")
print(f"Peso: {peso:.1f}")