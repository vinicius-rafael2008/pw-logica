idade = int(input("qual sua idade:"))
altura = float(input("qual sua altura:"))

if idade < 4:
    print("entrada gratuita ! precisa de acompanhamento !")
elif idade <= 12 and altura >= 1.20:
    print("meia-entrada infantil.pode ir em todos os brinquedos!")
elif idade <= 12 and altura <1.20:
    print("meia-entrada infantil. apenas brinquedos para crianças!")
elif idade >= 13 and idade <= 64:
    print("entrada inteira!")
else:
    print("entrada gratuita para idosos (65+)!")


  
      



