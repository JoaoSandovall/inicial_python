# criando um dicionario 
pessoa = { 
    "nome": "joão",
    "idade": 30, 
    "cidade": "são paulo"
    }

print("dicionario: ", pessoa)

# acessando valores por chave

print("nome: ", pessoa["nome"])

pessoa["sobrenome"] = "Sandoval"
print("Sobrenome: ", pessoa["sobrenome"])

print("idade: ", pessoa["idade"])
print("cidade: ", pessoa["cidade"])

pessoa["idade"] = 31
print("idade atualizada: ", pessoa["idade"])

# removendo chave-valor
del pessoa["sobrenome"]
print("dicionario: ", pessoa)

# Métodos: Keys(), values(), items()
chaves = list (pessoa.keys())
print("Chaves do dicionario: ", chaves)
print("Primeira chave: ", chaves[0])

# Métodods values
valores =  list (pessoa.values())
print("valores do dicionario: ", valores)
print("primeiro valor: ", valores[0])

# Métodos items
itens = list (pessoa.items())
print("pares Chaves/Valor: ", itens)
print("primeira Chave/Valor: %s = %s" % (itens[0][0], itens[0][1]))

player = {
    "nome": "joao",
    "level": 1,
    "hp": 100,
    "exp": 0,
    "dano": 5,
}

# Inimigos

npcs = [
    { "nome": "chefe", "dano": 20, "hp": 80, "exp": 20},
    { "nome": "coveiro", "dano": 10, "hp": 35, "exp": 10},
    { "nome": "goblin", "dano": 5, "hp": 15, "exp": 5}   
]

