SalarioPorHora = float(input("Insira quanto você recebe por hora trabalhada: "))
HorasTrabalhadas = float(input("Insira quantas horas você trabalha por dia: "))
DiasTrabalhadosSemana = float(input("Insira quantos dias você trabalha por semana: "))
ImpostoRenda = 0.11
INSS = 0.08
Sindicato = 0.05

SalarioBruto = SalarioPorHora * HorasTrabalhadas * DiasTrabalhadosSemana * 4
SalarioComDesconto = SalarioBruto - (SalarioBruto * ImpostoRenda) - (SalarioBruto* INSS) - (SalarioBruto * Sindicato)

print(f"Seu salário Bruto no mês é : R$ {SalarioBruto:.2f}")
print(f"Valor INSS :R${SalarioBruto * INSS:.2f}")
print(f"Valor do importo de renda: R${SalarioBruto * ImpostoRenda:.2f}")
print(f"Valor Sindicato: R$ {SalarioBruto * Sindicato:.2f}")
print(f"Seu salário com todos os descontos é: R$ {SalarioComDesconto}")