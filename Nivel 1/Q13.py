num1=int(input("Digite um numero de 1 a 10 "))
while num1 < 1 or num1 > 10:
    print("O numero tem que ser de 1 a 10.")
    num1=int(input("Digite um numero de 1 a 10 "))
print(f"Numero aceito: {num1}")