n1 = float(input("Primeiro valor: "))
n2 = float(input("Segundo valor: "))
opcao= 0

while opcao != 5:
    opcao=int(input("[1] somar\n[2] multiplicar\n[3] maior\n[4] novos números\n[5] sair do programa\nQual é a sua opção? "))
    if opcao == 1:
        soma = n1 + n2
        print(f"A soma é de {n1} + {n2} = {soma}")

    elif opcao == 2:
        multi = n1 * n2
        print(f"A soma é de {n1} x {n2} = {multi}")

    elif opcao == 3:
            if n1> n2:
                 print(f"o Maior número é {n1}")

            elif n2 > n1:
                 print(f"O Maior número é {n2}")

            else:
                 print(f"Ambos os números são iguais")

    elif opcao == 4:
        n1 = float(input("Digite novamente! Primeiro valor: "))
        n2 = float(input("Segundo valor: "))

    elif opcao == 5:
         print("Finalizando...")

    else:
        print("Opção inválida. Tente novamente.")

print("Fim do programa!")