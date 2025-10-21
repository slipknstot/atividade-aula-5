print("Bem-vindo ao sistema de média escolar!")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2) / 2
if media >= 7:
    print(f"Parabéns! Você foi aprovado com média {media:.2f}.")
elif 5 <= media < 7:
    print(f"Você está de recuperação com média {media:.2f}.")
else:
    print(f"Infelizmente, você foi reprovado com média {media:.2f}.")