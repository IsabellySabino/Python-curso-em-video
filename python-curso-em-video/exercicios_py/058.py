import random 
n_secreto = random.randint(0, 10)
print("Sou seu computador ...\nAcabei de pensar em um número entre 0 e 10")
n= int(input("Será que você consegue adivinhar qual foi?\nQual o seu palpite? "))
palpites = 0

while n != n_secreto:
    if n < n_secreto:
        n = int(input("Mais... Tente mais uma vez.\nQual o seu palpite? "))
        palpites += 1 

    else:
        n = int(input("Menos... Tente mais uma vez.\nQual o seu palpite? "))
        palpites += 1 

palpites += 1
print(f"Acertou com {palpites} tentativa(s)")