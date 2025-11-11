# Cadastro de Hospede Pousada São Gonçalo

hospedes = []

def mostrar_menu():
    print("\n===== SISTEMA DE CADASTRO DE HÓSPEDES =====")
    print("1. Cadastrar hóspede")
    print("2. Listar hóspedes")
    print("3. Alterar dados de um hóspede")
    print("4. Excluir hóspede")
    print("5. Sair")

def label_para_exibir(chave: str) -> str:
# Transforma nomes de campos como 'data_nascimento' em 'Data Nascimento'
    return chave.replace('_', ' ').title()

def cadastrar_hospede():
    print("\n=== Dados do Hóspede ===")
    nome_hospede = input("Hóspede: ").strip()
    nacionalidade = input("Nacionalidade: ").strip()
    data_de_nascimento = input("Data de Nascimento: ").strip()
    documento_de_identidade = input("RG: ").strip()
    cpf = input("CPF: ").strip()
    passaporte = input("Passaporte: ").strip()
    endereco = input("Endereço: ").strip()
    bairro = input("Bairro: ").strip()
    cidade = input("Cidade: ").strip()
    uf = input("UF: ").strip()
    cep = input("CEP: ").strip()
    telefone = input("Telefone: ").strip()
    email = input("E-mail: ").strip()

    hospede = {
        "nome": nome_hospede,
        "nacionalidade": nacionalidade,
        "data_nascimento": data_de_nascimento,
        "rg": documento_de_identidade,
        "cpf": cpf,
        "passaporte": passaporte,
        "endereco": endereco,
        "bairro": bairro,
        "cidade": cidade,
        "uf": uf,
        "cep": cep,
        "telefone": telefone,
        "email": email
    }

    hospedes.append(hospede)
    print(f"\nHóspede '{nome_hospede}' cadastrado com sucesso!")

def listar_hospedes():
    if not hospedes:
        print("\nNenhum hóspede cadastrado.")
        return

    print("\n=== Lista de Hóspedes ===")
    for i, h in enumerate(hospedes, start=1):
        print(f"\n[{i}] {h.get('nome','')} - {h.get('cpf','')}")
        print(f"  Nacionalidade: {h.get('nacionalidade','')}")
        print(f"  Nascimento: {h.get('data_nascimento','')}")
        print(f"  RG: {h.get('rg','')} | Passaporte: {h.get('passaporte','')}")
        print(f"  Endereço: {h.get('endereco','')}, {h.get('bairro','')} - {h.get('cidade','')}/{h.get('uf','')}")
        print(f"  CEP: {h.get('cep','')} | Telefone: {h.get('telefone','')} | E-mail: {h.get('email','')}")

def alterar_hospede():
    if not hospedes:
        print("\nNenhum hóspede cadastrado para alterar.")
        return

    listar_hospedes()

    try:
        indice = int(input("\nDigite o número do hóspede que deseja alterar: ")) - 1
        if indice < 0 or indice >= len(hospedes):
            print("Número inválido.")
            return

        hospede = hospedes[indice]
        print("\nDigite os novos dados (deixe em branco para manter o atual):")

        chaves = [
            'nome', 'nacionalidade', 'data_nascimento', 'rg', 'cpf',
            'passaporte', 'endereco', 'bairro', 'cidade', 'uf', 'cep',
            'telefone', 'email'
        ]

        for chave in chaves:
            atual = hospede.get(chave,'')
            novo_valor = input(f"{label_para_exibir(chave)} ({atual}): ").strip()
            if novo_valor:
                hospede[chave] = novo_valor

        print("\nDados do hóspede atualizados com sucesso!")
    except ValueError:
        print("Digite um número válido.")

def excluir_hospede():
    if not hospedes:
        print("\nNenhum hóspede cadastrado para excluir.")
        return

    listar_hospedes()

    try:
        indice = int(input("\nDigite o número do hóspede que deseja excluir: ")) - 1
        if 0 <= indice < len(hospedes):
            removido = hospedes.pop(indice)
            print(f"\nHóspede '{removido.get('nome','')}' removido com sucesso!")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite um número válido.")

# Loop principal
while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        cadastrar_hospede()
    elif opcao == "2":
        listar_hospedes()
    elif opcao == "3":
        alterar_hospede()
    elif opcao == "4":
        excluir_hospede()
    elif opcao == "5":
        print("\nEncerrando o sistema... até logo!")
        break
    else:
        print("Opção inválida, tente novamente.")
