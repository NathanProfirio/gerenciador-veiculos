import sqlite3 as connector

def inicializar_banco():
    conn = connector.connect("veiculos.db")

    conn.execute("PRAGMA foreign_keys = ON")

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Pessoa (
        CPF TEXT PRIMARY KEY,
        Nome TEXT NOT NULL,
        Nascimento TEXT NOT NULL
    )
    """)

 
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Veiculo (
        Placa TEXT PRIMARY KEY,
        Cor TEXT NOT NULL,
        CPF_Proprietario TEXT NOT NULL,

        FOREIGN KEY (CPF_Proprietario)
        REFERENCES Pessoa(CPF)
    )
    """)

    conn.commit()

    return conn


def cadastrar_pessoa(conexao):
    cursor = conexao.cursor()

    nome = input("Nome: ")
    cpf = input("CPF: ")
    nascimento = input("Nascimento: ")

    try:
        cursor.execute("""
        INSERT INTO Pessoa (CPF, Nome, Nascimento)
        VALUES (?, ?, ?)
        """, (cpf, nome, nascimento))

        conexao.commit()

        print("\nPessoa cadastrada com sucesso!\n")

    except connector.IntegrityError:
        print("\nERRO: Já existe uma pessoa cadastrada com esse CPF.\n")

    except Exception as erro:
        print(f"\nErro inesperado: {erro}\n")


def cadastrar_veiculo(conexao):
    cursor = conexao.cursor()

    placa = input("Placa: ")
    cor = input("Cor: ")
    cpf = input("CPF do proprietário: ")

    try:
        cursor.execute("""
        INSERT INTO Veiculo (Placa, Cor, CPF_Proprietario)
        VALUES (?, ?, ?)
        """, (placa, cor, cpf))

        conexao.commit()

        print("\nVeículo cadastrado com sucesso!\n")

    except connector.IntegrityError:
        print("\nERRO: Placa já cadastrada ou proprietário inexistente.\n")

    except Exception as erro:
        print(f"\nErro inesperado: {erro}\n")


def listar_relatorio(conexao):
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT
        Pessoa.Nome,
        Veiculo.Placa,
        Veiculo.Cor
    FROM Pessoa
    JOIN Veiculo
        ON Pessoa.CPF = Veiculo.CPF_Proprietario
    """)

    resultados = cursor.fetchall()

    print("\n===== RELATÓRIO =====\n")

    if len(resultados) == 0:
        print("Nenhum registro encontrado.\n")
        return

    for nome, placa, cor in resultados:
        print(f"Proprietário: {nome}")
        print(f"Placa: {placa}")
        print(f"Cor: {cor}")
        print("-" * 30)



def menu():
    conexao = inicializar_banco()

    while True:

        print("\n===== SISTEMA =====")
        print("1 - Cadastrar Pessoa")
        print("2 - Cadastrar Veículo")
        print("3 - Listar Relatório")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_pessoa(conexao)

        elif opcao == "2":
            cadastrar_veiculo(conexao)

        elif opcao == "3":
            listar_relatorio(conexao)

        elif opcao == "4":
            print("\nEncerrando sistema...")
            conexao.close()
            break

        else:
            print("\nOpção inválida!\n")



if __name__ == "__main__":
    menu()