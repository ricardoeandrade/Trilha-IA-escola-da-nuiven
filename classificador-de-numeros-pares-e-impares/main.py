def classificar_numeros():
    print("=== Classificação de Números ===")
    pares = 0
    impares = 0

    while True:
        num = input("Digite um número (ou 'sair' para encerrar): ")
        if num.lower() == "sair":
            break
        if not num.isdigit():
            print("Digite apenas números ou 'sair'.")
            continue

        num = int(num)
        if num % 2 == 0:
            pares += 1
            print(f"{num} é PAR")
        else:
            impares += 1
            print(f"{num} é ÍMPAR")

    print(f"Total de pares: {pares}")
    print(f"Total de ímpares: {impares}")


classificar_numeros()

