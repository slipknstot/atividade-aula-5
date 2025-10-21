login = "admin"
senha = "1234"
input_login = input("Digite o login: ")
input_senha = input("Digite a senha: ")
if input_login == login and input_senha == senha:
    print("Login bem-sucedido!")
else:
    print("Login ou senha incorretos.")