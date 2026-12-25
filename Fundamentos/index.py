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