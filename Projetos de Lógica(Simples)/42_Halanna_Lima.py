nivelSuspeito = 0
perguntas = [
    "Por acaso você telefonou para a vítima? (1-sim 2-não): ",
    "Você esteve no local do crime? (1-sim 2-não): ",
    "Moras perto da vítima? (1-sim 2-não): ",
    "Devia alguma quantia para a vítima? (1-sim 2-não): ",
    "Já trabalhou com ou para a vítima? (1-sim 2-não): "
]

for pergunta in perguntas:
    resposta = input(pergunta)
    if resposta == "1":
        nivelSuspeito += 1
if nivelSuspeito == 2:
    print("Você é suspeito")
elif nivelSuspeito == 3 or nivelSuspeito == 4:
    print("Você é Cúmplice")
elif nivelSuspeito == 5:
    print("Você é o Assasino")
else:
    print("Você é inocente")
