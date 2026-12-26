#lista pode mudar, tupla não pode mudar, set não aceita repetição

frutasList = ["maçã", "banana", "laranja", "uva", "pera"]

#tamanho da lista
print(len(frutasList))

#item da lista
print(frutasList.index("banana"))

#adicionar item na lista
frutasList.append("abacaxi")
print(frutasList)

#ordernar lista
frutasList.sort()
print(frutasList)

#copiar lista e remove
frutasList2 = frutasList.copy()
frutasList2.remove("banana")
print(frutasList2)

#remove tudo
frutasList2.clear()
print(frutasList2)

