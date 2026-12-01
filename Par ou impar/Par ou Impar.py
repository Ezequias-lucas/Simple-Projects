from random import randrange
vitorias = 0
while True:
    comp = randrange(1,10)
    player = int(input("digite um número: "))
    escolha = int(input("escolha par ou impar[1/2]\n"))
    if escolha == 1:
        print(f"o computador escolheu \n{comp}")
        if (comp+player) %2 == 0:
            print("OBA VC GANHOU UUHUU!!")
            vitorias += 1
        else:
            print("GAME OVER")
            break
    elif escolha == 2:
        print(f"o computador escolheu \n{comp}")
        if not(comp+player) %2 == 0:
            print("OBA VC GANHOU UUHUU!!")
            vitorias += 1
        else:
            print("GAME OVER")
            break
    else:
        print("faça uma escolha valida!!!")
    print(f"numero de vitorias: {vitorias}")