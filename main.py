perguntas =[
    "capital do brasil",
    "capital da Argentina",
    "capital do japao",
    "capital da frança",
    "capital da alemanha"
]
respostas =["brasilia","buenos aires," "toquio","paris", "berlim"]

acertou =0

print("===== QUIZ DE CAPITAIS =====")

for i in range(len(perguntas)):
    resposta =input(f"{i + 1}. {perguntas[i]}?")

    if resposta.lower().strip() == resposta[i]:
        print("correto!")
        acertos += 1
        
    else:
      print(f"Errado! Era {respostas[i].title()}")

print(f"/nVoce acertou {acertos} de {len(perguntas)}")

nota = acertos / len(perguntas) * 10
print(f"nota: {nota:.1f}")

if nota >= 7:
  print("Aprovado")

else:






 




