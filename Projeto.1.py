from datetime import date, timedelta

def calcular_montante(capital, taxa, meses):
    return capital * (1 + taxa / 100) ** meses

try:
    tipo = input("CDB ou LCI: ")
    capital = float(input("Capital: "))
    taxa = float(input("Taxa mensal (%): "))
    meses = int(input("Meses: "))

    montante = calcular_montante(capital, taxa, meses)
    vencimento = date.today() + timedelta(days=meses * 30)

    print(f"\nTipo: {tipo.upper()}")
    print(f"Capital: R$ {capital:.2f}")
    print(f"Montante: R$ {montante:.2f}")
    print(f"Vencimento: {vencimento.strftime('%d/%m/%Y')}")

except ValueError:
    print("Erro! Digite apenas números para capital, taxa e meses.")

input("\nEnter para sair...")