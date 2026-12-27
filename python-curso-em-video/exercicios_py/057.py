sexo = input("Informe seu sexo : [M/F] ").upper().strip()

while sexo not in "MF" :
    sexo = input("Dados Inválidos.  Informe seu sexo : ").upper().strip()
   
print(f"Sexo {sexo} resgistrado com sucesso!")
        