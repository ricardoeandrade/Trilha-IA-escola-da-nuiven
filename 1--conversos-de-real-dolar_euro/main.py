# Dados da conversão
valor_reais = 100.00
taxa_dolar = 5.20
taxa_euro = 6.15

# Cálculo da conversão
valor_dolar = valor_reais / taxa_dolar
valor_euro = valor_reais / taxa_euro

# Exibição dos resultados
print("===== Conversor de Moeda =====")
print(f"Valor em Reais: R$ {valor_reais:.2f}")
print(f"Valor em Dólares: $ {valor_dolar:.2f}")
print(f"Valor em Euros: € {valor_euro:.2f}")