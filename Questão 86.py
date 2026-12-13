def importar_alunos(caminho):
    aceitos = []
    rejeicoes = []

    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            for numero_linha, linha in enumerate(arquivo, start=1):
                campos = linha.rstrip("\n").split(";")

                if len(campos) != 2:
                    rejeicoes.append(
                        (numero_linha, "Formato incorreto")
                    )
                    continue

                nome = campos[0].strip()
                texto_nota = campos[1].strip()

                if not nome:
                    rejeicoes.append(
                        (numero_linha, "Nome vazio")
                    )
                    continue

                try:
                    nota = float(texto_nota)
                except ValueError:
                    rejeicoes.append(
                        (numero_linha, "Falha na conversão")
                    )
                    continue

                if not math.isfinite(nota):
                    rejeicoes.append(
                        (numero_linha, "Nota não finita")
                    )
                    continue

                if not 0 <= nota <= 10:
                    rejeicoes.append(
                        (numero_linha, "Nota fora da faixa de 0 a 10")
                    )
                    continue

                aceitos.append({
                    "nome": nome,
                    "nota": nota
                })

    except FileNotFoundError:
        print("Arquivo não encontrado.")
        return [], []

    return aceitos, rejeicoes


aceitos, rejeicoes = importar_alunos("notas.txt")

print("Registros aceitos:")
for aluno in aceitos:
    print(aluno)

print("\nRelatório das rejeições:")
for linha, motivo in rejeicoes:
    print(f"Linha {linha}: {motivo}")