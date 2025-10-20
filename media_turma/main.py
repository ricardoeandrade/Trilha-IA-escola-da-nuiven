def media_turma():
    print("=== Registro de Notas ===")
    qtd = int(input("Quantos alunos na turma? "))
    notas = []

    for i in range(qtd):
        nota = float(input(f"Digite a nota do aluno {i+1}: "))
        notas.append(nota)

    media = sum(notas) / len(notas)
    print(f"A média da turma é: {media:.2f}")


media_turma()
