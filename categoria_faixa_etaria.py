print(" --- Categoria por Faixa Etária ---")
idade = int(input("Digite a sua idade: "))
if idade <= 12:
    categoria = "Criança"
    print(f"Sua categoria é: {categoria}")
elif 13 <= idade <= 17:
    categoria = "Adolescente"
    print(f"Sua categoria é: {categoria}")
elif 18 <= idade <= 64:
    categoria = "Adulto"
    print(f"Sua categoria é: {categoria}")
else:
    categoria = "Idoso"
    print(f"Sua categoria é: {categoria}")