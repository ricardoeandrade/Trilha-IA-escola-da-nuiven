# Conversor de Temperatura
print("Unidades disponíveis: Celsius (C), Fahrenheit (F), Kelvin (K)")
valor = float(input("Digite a temperatura: "))
origem = input("Digite a unidade de origem (C/F/K): ").upper()
destino = input("Digite a unidade de destino (C/F/K): ").upper()

temp_celsius = 0

# Converter para Celsius primeiro
if origem == "C":
    temp_celsius = valor
elif origem == "F":
    temp_celsius = (valor - 32) * 5/9
elif origem == "K":
    temp_celsius = valor - 273.15
else:
    print("Unidade de origem inválida!")
    exit()

# Converter de Celsius para destino
if destino == "C":
    resultado = temp_celsius
elif destino == "F":
    resultado = (temp_celsius * 9/5) + 32
elif destino == "K":
    resultado = temp_celsius + 273.15
else:
    print("Unidade de destino inválida!")
    exit()

print(f"{valor} {origem} = {resultado:.2f} {destino}")