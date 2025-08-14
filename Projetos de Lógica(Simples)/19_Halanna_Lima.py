import math
AreaPraPintar = float(input("Digite o tamanho em metros quadrados da área a ser pintada: "))
LitrosTintasGastos = AreaPraPintar / 3
QuantidadeLatasTinta = math.ceil(LitrosTintasGastos / 18)  # arredonda para cima
PrecoPorLata = 80

ValorTotal = QuantidadeLatasTinta * PrecoPorLata

print(f"Você precisará de {LitrosTintasGastos:.2f} litros de tinta.")
print(f"Quantidade de latas a comprar: {QuantidadeLatasTinta}")
print(f"Preço total: R$ {ValorTotal:.2f}")
