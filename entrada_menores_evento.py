print("--- Acesso ao Evento ---")
idade = int(input("Digite sua idade: "))
pais_presente = input("Você está acompanhado dos pais? (s/n): ")
if idade >= 18:
    print("Acesso permitido. Bem-vindo ao evento!")
elif idade < 18 and pais_presente.lower() == 's':
    print("Acesso permitido. Bem-vindo ao evento!")
else:
    print("Acesso negado. Menores de idade devem estar acompanhados dos pais.")
    