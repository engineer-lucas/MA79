# Esse arquivo foi feito por: Gustavo Silveira

motores_weg = []

def cadastrar_motores():
    print("\n--- Cadastro de Motores ---")
    modelo = input("Digite o modelo do motor: ")
    potencia = input("Digite a potência do motor (em HP): ")
    tensao = input("Digite a tensão do motor (em V): ")

    motor = { 
    "modelo" : modelo,
    "potencia" : potencia,
    "tensao" : tensao
    }

    motores_weg.append(motor)
    print(f"\nMotor {modelo} cadastrado com sucesso!")
    
cadastrar_motores()


