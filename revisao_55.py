# Peça ao usuário uma palavra e exiba-a invertida, sem usar [::-1].
# Dica: utilize um for percorrendo de trás para frente ou reversed().
palavra = str(input("Insere qualquer palavra: "))
for i in reversed(palavra):
    print(i)