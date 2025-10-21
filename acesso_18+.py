print("--- Acesso a Conteudo Restrito ---")
usuario = input("Digite seu nome de usuário: ")
idade = int(input("Digite sua idade: "))
if idade >= 18:
    print(f"Acesso permitido. Bem-vindo, {usuario}!")
else:
    print(f"Acesso negado. Desculpe, {usuario}, você precisa ser maior de idade para acessar este conteúdo.")