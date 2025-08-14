pescaDiaria = float(input("Olá João quantos kg de peixe o senhor pescou hoje? "))
excesso = pescaDiaria - 50
valorMulta = excesso * 4

if pescaDiaria > 50:
    print(f"Seu João você pescou {pescaDiaria:.2f} Kg hoje e excedeu os 50 kg em {excesso:.2f}KG portanto, irá pagar uma multa de: R$ {valorMulta:.2f}")
else:
    print("A pesca de hoje não excedeu limite")
