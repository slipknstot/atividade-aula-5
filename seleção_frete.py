print("Verificador de frete")
valor = float(input("Digite o valor da compra: R$ "))
local = input("Digite o local de entrega (Capital/Interior): ").lower()
if local == "capital":
    if valor >= 100:
        print("Frete grátis para Capital!")
    else:
        print("Frete para Capital: R$ 20,00")
elif local == "interior":
    if valor >= 100:
        print("Frete grátis para Interior!")
    else:
        print("Frete para Interior: R$ 30,00")