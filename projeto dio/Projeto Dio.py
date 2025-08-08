print ("Bem-vindo guerreiro")
nome = input ("Digite o seu nome para entrar na guilda:")
xp = int ( input("Digite sua quantidade de xp:") )



if xp <= 1000:
    print ("O aventureiro", nome, "é rank ferro")
elif xp > 1001 and xp <= 2000:
    print ("O aventureiro", nome, "é rank bronze")
elif xp > 2001 and xp <= 5000:
    print ("O aventureiro", nome, "é rank prata")
elif xp > 5001 and xp <= 7000:
    print ("O aventureiro", nome, "é rank ouro")
elif xp > 7001 and xp <= 8000:
    print ("O aventureiro", nome, "é rank platina")
elif xp > 8001 and xp <= 9000:
    print ("O aventureiro", nome, "é rank ascendente")
elif xp > 9001 and xp <= 10000:
    print ("O aventureiro", nome, "é rank imortal")
elif xp > 10000 and xp <= 10001:
    print ("O aventureiro", nome, "é rank radiante")

