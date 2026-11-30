import random

senha = random.randint(1,20)
tentativas =0

print("Pensei num numero de 1 a 20.tente adivinhar!")

while True:
    palpite = int (input("/nSeu palpite:"))
    tentativas += 1


    if palpite == senha:
        print(f"Acertou em {tentativas}tentativas!")
        break
    elif palpite <senha:
        print("Muito baixo! tenta um numero maior!")
    else:
        print("Muito alto! tenta um numero menor!")

    if tentativas <= 3:
            print("Excelente,  voce é muito bom!")
    elif tentativas <= 6:
         print("nada mal!")
    else:
         print("foi dificil hein!")

