print("exemplo de importação de módulo padrão")
import math
from math import sqrt

raiz_quadrada = sqrt(25)
print(f"raiz quadrada de 25 é {raiz_quadrada}")

print("\nExemplo de ciração e utlização de um modulo personalizado")
import meumodulo

mensagem = meumodulo.saudacao("joao")
resultado_dobro = meumodulo.dobro(5)
print(mensagem)
print(f"O dobro de 5 é {resultado_dobro}")