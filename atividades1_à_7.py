#Exercício 1 - Saudação
print("Olá, mundo!")

#Exercício 2 - Conhecendo o usuário
nome = input("Digite seu nome: ")
print(f"Seja bem-vindo(a), {nome}!")

#Exercício 3 - A soma de números
num_1 = float(input(f"{nome}, Digite um número = "))
num_2 = float(input(f"{nome}, Digite outro número = "))
soma = num_1 + num_2 
print(soma)

#Exercício 4 - Maior de dois números
num_1 = float(input(f"{nome}, Digite um número = "))
num_2 = float(input(f"{nome}, Digite outro número = "))
if num_1 > num_2:
   print(f"{num_1} é maior que {num_2}")
elif num_2 > num_1:
   print(f"{num_2} é maior que {num_1}")
elif num_1 == num_2:
   print("Ambos são iguais!")
else:
  print("Tente novamente!")

#Exercício 5 - Conversor de Temperatura
temp_C = float(input("Digite a temperatura ºC = "))
temp_F = (temp_C * 9/5) + 32
print(f"A temperatura de {temp_C} ºC corresponde a {temp_F} ºF")

#Exercício 6 - Calculadora de Média
nota_1 = float(input("Digite sua nota = "))
nota_2 = float(input("Digite sua nota = "))
nota_3 = float(input("Digite sua nota = "))
media = (nota_1 + nota_2 + nota_3) / 3
print(media)
if media >= 7:
  print("Aprovado!")
else:
  print("Reprovado!")

#Exercício 7 - Restrição de menor de idade
idade = int(input("Digite a sua idade = "))
if idade < 18:
  print("Você é menor de idade!")
else:
  print("Você é maior de idade!")
