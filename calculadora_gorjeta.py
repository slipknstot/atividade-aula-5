print("--- CALCULADORA DE GORJETA ---")
conta = float(input("Digite o valor da conta: R$ "))
porcentagem_gorjeta = float(input("Digite a porcentagem da gorjeta (ex: 10 para 10%): "))
gorjeta = conta * (porcentagem_gorjeta / 100)
total = conta + gorjeta
print(f"Gorjeta: R$ {gorjeta:.2f}")
print(f"Total a pagar: R$ {total:.2f}")