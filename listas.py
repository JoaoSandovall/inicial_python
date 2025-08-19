# Declaração

minha_lista = [1, 2, 3, 4, 5, "joao", True, False]

print("exemplo: ", minha_lista)

# Elementos de lista

print("minha_lista[0] : ", minha_lista[0])
print("minha_lista[1] : ", minha_lista[1])
print("minha_lista[1:7] : ", minha_lista[3:7])
print("minha_lista[:6] : ", minha_lista[:6])
print(minha_lista[1])

# Método append()
minha_lista.append(6)
print("apos append: ", minha_lista)

# Método aindice()
indice = minha_lista.index(6)
print("indice do elemento 6: ", indice)

minha_lista.insert(2, 10)
print("Após o insert: ", minha_lista)

# Método pop
elemento_removido = minha_lista.pop(3)

print("elemento removido: ", elemento_removido)
print("lista com o elemento: ", minha_lista)

# Método remove
minha_lista.remove(True)
print("Após reomove(True): ", minha_lista)

# Método sort

minha_lista.sort()
print("Apos o sort: ", minha_lista)
