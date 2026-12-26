"""
Multi-line comment

"""

# This is a single line comment

vLocal = 5 + 1
print(vLocal)

#tipo de variavel
print(type(vLocal))

#input
name = input("Digite seu nome:\n")
print ("Olá, ", name)
idade = int(input("Digite sua idade:\n"))
print("tipo do variavel:", type(idade), "\nIdade:", idade)

print(f"Olá, {name}. \n Você tem {idade} anos.")


#incremento de vaiavel
idade += 1

#multiplicação de string
line = "-"
description = "Descrição do produto"
print ("Linhas multiplicadas: ",line * 40)
print("Existe a palavra produto? ", "produto" in description)

#slice inicio:fim (sempre -1):passo | passo negativo é voltando exemplo: -1
print ("Slice: ", description[2:5:2])

print(description.upper())
print(description.lower())
print(description.title())
print(description.center(15,'-'))
print(description.find("u"))
print(description.replace("cri","CRI"))
print(description.split(','))




