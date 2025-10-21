print("--- Conversor de Moeda ---")
valor_reais = float(input("Digite o valor em Reais (R$): "))
cotacao_dolar = float(input("Digite a cotação do Dólar (R$): "))
valor_dolar = valor_reais / cotacao_dolar
print(f"O valor em Dólares (US$) é: {valor_dolar: .2f}")