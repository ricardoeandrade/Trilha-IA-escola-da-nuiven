def verificar_senha():
    print("=== Verificação de Senha ===")
    senha = input("Digite sua senha: ")

    if len(senha) < 8:
        print("Senha fraca: precisa ter pelo menos 8 caracteres.")
    elif not any(char.isdigit() for char in senha):
        print("Senha fraca: precisa ter pelo menos um número.")
    else:
        print("Senha válida!")


verificar_senha()