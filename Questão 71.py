alunos = {
    "1001": "Ana",
    "1002": "Bruno",
    "1003": "Carla"
}

# Conjunto: matrículas com presença registrada
presentes = set()

def registrar_presenca(matricula):
    if matricula not in alunos:
        print("Matrícula não cadastrada.")
    elif matricula in presentes:
        print("Presença já registrada.")
    else:
        presentes.add(matricula)
        print("Presença registrada.")

registrar_presenca("1001")
registrar_presenca("1001")
registrar_presenca("9999")
registrar_presenca("1003")

print("\nAlunos presentes:")
for matricula in sorted(presentes):
    print(matricula, "-", alunos[matricula])