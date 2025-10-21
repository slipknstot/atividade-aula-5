print("---- Verificador de Idade para Votação ----")
idade = int(input("Digite sua idade: "))
if idade < 16:
    print("Você não pode votar.")
elif 16 <= idade < 18 or idade >= 70:
    print("Você está apto a votar")
else:
    print("Você é obrigado a votar.")