# if, elisf e else

# exemplo de if 
idade = 19
print("exemplo de comando if")
if idade >= 18:
    print("Voce é maior de idade.")
else:
    print("Voce é menor de idade.")

idade = int( input("informe a sua idade: "))

if idade >= 18:
    print("PERMITIDO")
else:
    print("BLOQUEADO")
    
salario = float(input("informe o salário: "))

if salario <= 3000:
    print("programador junior")
elif salario > 3000 and salario <= 6000:
    print("programador pleno")
elif salario > 6000 and salario <= 15000:
    print("programador senior")
else:
    print("gerente de projetos")