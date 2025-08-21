def saudacao(nome):
    print(f"olá, {nome}!")
    
print("\n Chamando a função saudacao: ")
saudacao("Alice")
saudacao("Bob")

def quadrado(numero):
    resultado = numero ** 2 
    return resultado

print("\nChamando função quadrado: ")
resultado_quadrado = quadrado(6)
print("Resultado da funcao quadrado", resultado_quadrado)

# Função de multiplos parametros

def soma (numero1, numero2):
    resultado = numero1 + numero2
    return resultado

print("\n Chamando a função soma: ")
numero1 = 20
numero2 = 50
resultado_soma = soma(numero1, numero2)
print("A soma do numero %s e numero %s é: %s " % (numero1, numero2, resultado_soma))