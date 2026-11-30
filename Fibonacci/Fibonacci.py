contador = 0
flag = int(input("digite a quantidade de termos: "))

a = 0
b = 1
while contador < flag:
    print(f"(termo {contador+1}) = {a+b}")
    c = a+b
    a = b
    b = c
    contador += 1
