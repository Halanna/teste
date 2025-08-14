ComprimentoRodivia = 100
VelocidadeMedia = int(input("Insira a velocidade média que você pecorreu essa rodovia: "))
MinutosGastos = (ComprimentoRodivia / VelocidadeMedia )* 60

print(f"Você gastou {MinutosGastos:.2f} para pecorrer a Rodovia numa velocidade de {VelocidadeMedia}KM/H")