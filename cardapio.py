print("--- Cardápio Lanchonete ---")
print("1. Hambúrguer - R$ 15,00")
print("2. Cachorro Quente - R$ 10,00")
print("3. Batata Frita - R$ 8,00")
print("4. Refrigerante - R$ 5,00")
print("5. Salada - R$ 12,00")
item = int(input("Escolha o número do item que deseja pedir: "))
if item == 1:
    print("Você pediu um Hambúrguer.")
elif item == 2:
    print("Você pediu um Cachorro Quente.")
elif item == 3:
    print("Você pediu uma Batata Frita.")
elif item == 4:
    print("Você pediu um Refrigerante.")
elif item == 5:
    print("Você pediu uma Salada.")
else:
    print("Item inválido. Por favor, escolha um número entre 1 e 5.")