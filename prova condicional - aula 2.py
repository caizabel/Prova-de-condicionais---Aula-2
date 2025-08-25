velocidade = float(input("Digite a velocidade do carro em km/h:"))
if velocidade > 80:
    multa = (velocidade - 80) * 20
    print(f"Você foi multado! O valor da multa é R$ {multa:.2f}")
else:
    print("Você está dentro do limite de velocidade.")

