
import json
import os
import tempfile
from datetime import datetime

ARQUIVO = "agenda.json"
agenda = {}


def validar_data(data):
    try:
        return datetime.strptime(data, "%Y-%m-%d").strftime("%Y-%m-%d") == data
    except (ValueError, TypeError):
        return False


def validar_horario(horario):
    try:
        return datetime.strptime(horario, "%H:%M").strftime("%H:%M") == horario
    except (ValueError, TypeError):
        return False


def validar_reserva(r):
    campos = ("codigo", "sala", "data", "inicio", "fim")

    if not isinstance(r, dict) or not all(c in r for c in campos):
        raise ValueError("Reserva com campos ausentes ou formato invalido.")

    if not all(isinstance(r[c], str) for c in campos):
        raise ValueError("Todos os campos devem ser textos.")

    if not r["codigo"].strip() or not r["sala"].strip():
        raise ValueError("Codigo e sala nao podem ser vazios.")

    if not validar_data(r["data"]):
        raise ValueError("Data invalida. Use AAAA-MM-DD.")

    if not validar_horario(r["inicio"]) or not validar_horario(r["fim"]):
        raise ValueError("Horario invalido. Use HH:MM.")

    inicio = datetime.strptime(r["inicio"], "%H:%M")
    fim = datetime.strptime(r["fim"], "%H:%M")

    if inicio >= fim:
        raise ValueError("O inicio deve ser anterior ao fim.")


def ha_conflito(nova, reservas):
    inicio_novo = datetime.strptime(nova["inicio"], "%H:%M")
    fim_novo = datetime.strptime(nova["fim"], "%H:%M")

    for r in reservas.values():
        if r["sala"] == nova["sala"] and r["data"] == nova["data"]:
            inicio = datetime.strptime(r["inicio"], "%H:%M")
            fim = datetime.strptime(r["fim"], "%H:%M")

            if inicio_novo < fim and inicio < fim_novo:
                return r

    return None


def cadastrar():
    codigo = input("Codigo: ").strip()
    sala = input("Sala: ").strip()
    data = input("Data (AAAA-MM-DD): ").strip()
    inicio = input("Horario inicial (HH:MM): ").strip()
    fim = input("Horario final (HH:MM): ").strip()

    r = {
        "codigo": codigo,
        "sala": sala,
        "data": data,
        "inicio": inicio,
        "fim": fim
    }

    try:
        validar_reserva(r)

        if codigo in agenda:
            raise ValueError("Codigo ja cadastrado.")

        conflito = ha_conflito(r, agenda)
        if conflito:
            raise ValueError(
                f"Conflito com {conflito['codigo']}: "
                f"{conflito['inicio']}-{conflito['fim']}."
            )

        agenda[codigo] = r
        print("Reserva cadastrada com sucesso.")

    except ValueError as e:
        print("Erro:", e)


def cancelar():
    codigo = input("Codigo da reserva para cancelar: ").strip()

    if codigo not in agenda:
        print("Erro: codigo nao encontrado.")
        return

    del agenda[codigo]
    print("Reserva cancelada com sucesso.")


def consultar():
    sala = input("Sala: ").strip()
    data = input("Data (AAAA-MM-DD): ").strip()

    if not validar_data(data):
        print("Erro: data invalida.")
        return

    reservas = [
        r for r in agenda.values()
        if r["sala"] == sala and r["data"] == data
    ]
    reservas.sort(key=lambda r: r["inicio"])

    if not reservas:
        print("Nenhuma reserva encontrada.")
        return

    for r in reservas:
        print(
            f"Codigo: {r['codigo']} | Sala: {r['sala']} | "
            f"Data: {r['data']} | {r['inicio']} ate {r['fim']}"
        )


def salvar():
    temporario = None

    try:
        pasta = os.path.dirname(os.path.abspath(ARQUIVO))

        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            suffix=".tmp",
            dir=pasta,
            delete=False
        ) as f:
            temporario = f.name
            json.dump(list(agenda.values()), f, ensure_ascii=False, indent=4)
            f.flush()
            os.fsync(f.fileno())

        os.replace(temporario, ARQUIVO)
        temporario = None
        print("Agenda salva com sucesso.")

    except (OSError, TypeError, ValueError) as e:
        print("Erro ao salvar:", e)

    finally:
        if temporario and os.path.exists(temporario):
            try:
                os.remove(temporario)
            except OSError:
                pass


def carregar():
    global agenda

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            dados = json.load(f)

        if not isinstance(dados, list):
            raise ValueError("O JSON deve conter uma lista de reservas.")

        temporaria = {}

        for r in dados:
            validar_reserva(r)
            codigo = r["codigo"]

            if codigo in temporaria:
                raise ValueError(f"Codigo duplicado: {codigo}.")

            conflito = ha_conflito(r, temporaria)
            if conflito:
                raise ValueError(
                    f"Conflito entre {codigo} e {conflito['codigo']}."
                )

            temporaria[codigo] = r.copy()

        agenda = temporaria
        print("Agenda carregada com sucesso.")

    except (OSError, json.JSONDecodeError, ValueError) as e:
        print("Erro ao carregar:", e)
        print("A agenda em memoria foi mantida.")


def listar_todas():
    reservas = sorted(
        agenda.values(),
        key=lambda r: (r["data"], r["sala"], r["inicio"])
    )

    if not reservas:
        print("Agenda vazia.")
        return

    for r in reservas:
        print(
            f"{r['codigo']} | Sala {r['sala']} | {r['data']} | "
            f"{r['inicio']}-{r['fim']}"
        )


def menu():
    while True:
        print("\n=== AGENDA DE SALAS ===")
        print("1 - Cadastrar reserva")
        print("2 - Cancelar reserva")
        print("3 - Consultar reservas")
        print("4 - Salvar em JSON")
        print("5 - Carregar JSON")
        print("6 - Listar todas")
        print("0 - Sair")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar()
        elif opcao == "2":
            cancelar()
        elif opcao == "3":
            consultar()
        elif opcao == "4":
            salvar()
        elif opcao == "5":
            carregar()
        elif opcao == "6":
            listar_todas()
        elif opcao == "0":
            print("Programa encerrado.")
            break
        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    menu()
