idade=int(input("Qual sua idade?  "))
idade_dev=21
if idade == idade_dev:
    print("Nós temos a mesma idade!")
if idade < idade_dev:
    print(f"Eu sou mais velho que você {idade_dev-idade} anos haha!")
if idade > idade_dev:
    print(f"Wow, você é mais velho que eu {idade-idade_dev} anos!")