print("--- Verificação de Empréstimo ---")
salario = float(input("Digite o valor do seu salário: R$ "))
nome = bool(input("Você possui um nome com restrições? (True/False): "))
if salario >= 3000 and not nome:
    print("Empréstimo aprovado.")
else:
    print("Empréstimo negado.")