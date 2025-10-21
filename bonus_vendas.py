print("--- Cálculo de Comissão de Vendas ---")
meta_vendas = float(input("Digite o valor da meta de vendas: R$ "))
vendas_realizadas = float(input("Digite o valor das vendas realizadas: R$ "))
if vendas_realizadas >= meta_vendas:
    comissao = vendas_realizadas * 0.10
    print(f"Parabéns! Você atingiu a meta de vendas e recebeu 10% de bônus.")
else:
    print("Você não atingiu a meta de vendas. Sem bônus desta vez.")