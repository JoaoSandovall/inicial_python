print("Exemplo de captura de exceções")
try: 
    numero = int(input("Digite um número inteiro"))
    resultado = 10 / numero
    print(F"RESULTADO: {resultado}")
except ValueError as e:
        print(f"Erro de value: erros: {e}")
        raise ValueError("tipo de variaveis imcompativeis")
except Exception as e:
        print(f"Erro: {e}")
else:
    print(f"resultado:{resultado}")
finally: 
    print("Operação finalizada")