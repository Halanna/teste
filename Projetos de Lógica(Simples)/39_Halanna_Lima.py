velocidadeCarro = int(input("Qual velocidade que o carro está?: "))

limite = 50
tolerancia = limite * 1.10  

if velocidadeCarro <= limite:
    print("Nenhuma multa, parabéns por se comportar no trânsito!")
elif velocidadeCarro <= tolerancia:
    print("Velocidade excedida, mas dentro da tolerância de 10%. Nenhuma multa.")
else:
    excesso = velocidadeCarro - limite
    percentual_excesso = (excesso / limite) * 100

    print(f"Você excedeu o limite em {percentual_excesso:.2f}%.")

    if percentual_excesso <= 20:
        print("Infração MÉDIA - multa de R$ 130,16")
    elif percentual_excesso <= 50:
        print("Infração GRAVE - multa de R$ 195,23")
    else:
        print("Infração GRAVÍSSIMA - multa de R$ 880,41")
