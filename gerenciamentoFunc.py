print('Bem-Vindo a empresa do Hamon Nágera da Rosa')
print('-------------------------------------------')
print('--------------MENU PRINCIPAL---------------')

lista_funcionarios = []  
id_global = 123456     

def cadastrar_funcionario(id_funcionario):
    print("\nCadastro de Funcionário:")
    nome = input("Digite o nome do funcionário: ")
    setor = input("Digite o setor do funcionário: ")
    try:
        salario = float(input("Digite o salário do funcionário: "))
    except ValueError:
        print("Salário inválido. Cadastro cancelado.")
        return

    funcionario = {
        "id": id_funcionario,
        "nome": nome,
        "setor": setor,
        "salario": salario 
    }

    lista_funcionarios.append(funcionario.copy())
    print(f"Funcionário {nome} cadastrado com sucesso!\n")

def consultar_funcionarios():
    while True:
        print("\n 1. Consultar Todos")
        print("2. Consultar por Id")
        print("3. Consultar por Setor")
        print("4. Retornar ao menu principal")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("\n--- Todos os Funcionários ---\n")
            for funcionario in lista_funcionarios:
                print(funcionario)

        elif opcao == "2":
            try:
                id_pesquisa = int(input("Digite o ID do funcionário: "))
                encontrado = False
                for funcionario in lista_funcionarios:
                    if funcionario["id"] == id_pesquisa:
                        print(funcionario)
                        encontrado = True
                if not encontrado:
                    print("Funcionário com este ID não encontrado.")
            except ValueError:
                print("ID inválido.")

        elif opcao == "3":
            setor_pesquisa = input("Digite o setor: ")
            encontrados = [f for f in lista_funcionarios if f["setor"].lower() == setor_pesquisa.lower()]
            if encontrados:
                for funcionario in encontrados:
                    print(funcionario)
            else:
                print("Nenhum funcionário encontrado neste setor.")

        elif opcao == "4":
            return  

        else:
            print("Opção inválida. Tente novamente.")

def remover_funcionario():
    while True:
        try:
            id_remover = int(input("Digite o ID do funcionário a ser removido: "))
            for i, funcionario in enumerate(lista_funcionarios):
                if funcionario["id"] == id_remover:
                    print(f"Removendo funcionário: {funcionario['nome']}")
                    del lista_funcionarios[i]
                    return
            print("ID inválido. Tente novamente.")
        except ValueError:
            print("Digite um ID válido.")

while True:
    print("1. Cadastrar Funcionário")
    print("2. Consultar Funcionário")
    print("3. Remover Funcionário")
    print("4. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_funcionario(id_global)
        id_global += 1  

    elif opcao == "2":
        consultar_funcionarios()

    elif opcao == "3":
        remover_funcionario()

    elif opcao == "4":
        print("Saindo do programa.")
        break

    else:
        print("Opção inválida. Tente novamente.")