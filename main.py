# deposito | saque | extrato

def menu():

    menu = """
Escolha uma das opções abaixo:
[d] - depósito
[s] - saque
[e] - extrato
[nu] - novo usuário
[nc] - nova conta
[lc] - listar contas
[q] - sair
Opção: """

    return input(menu).lower().strip()


def depositar(saldo, valor_deposito, extrato, /):
    if valor_deposito > 0:
        saldo += valor_deposito
        extrato += f"+ Depósito: R${valor_deposito:.2f}\n"
        
    else:
        print("Depósito menor que zero")
    
    return saldo, extrato


def sacar(*, saldo, valor_saque, extrato, numero_saques):
    if valor_saque > LIMITE_SAQUE:
        print("Valor máximo de saque é de R$500,00")

    elif valor_saque > saldo:
        print("Saldo insulficiente para realizar saque!")

    elif numero_saques >= LIMITE_SAQUES_DIARIO:
        print("Numero máximo de saques atingido")

    elif valor_saque > 0:
        saldo -= valor_saque
        extrato += f"- Saque: R${valor_saque:.2f}\n"
        numero_saques += 1

    else:
        print("Valor inválido")

    return saldo, extrato, numero_saques


def ver_extrato(saldo, /, *, extrato):
    print()
    print("Extrato".center(30, "="))
    
    if extrato == "":
        print("Não foram realizadas movimentações.\n")

    else:
        print(f"{extrato}\n")
    
    print("Saldo".center(30, "="))
    print(f"R${saldo:.2f}\n")


def criar_usuario(usuarios):
    cpf = int(input("Informe seu cpf: "))
    usuario = filtar_usuario(cpf, usuarios)
    
    if usuario:
        print("\nJá existe usuário com esse CPF")
        return
    
    nome = input("Informe o nome completo: ").strip().title()
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ").strip()
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ")
    
    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})
    
    print("\n=== Usuário criado com sucesso! ===")


def filtar_usuario(cpf, usuarios):
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            return usuario
            
    return None


def criar_conta(agencia, numero_conta, usuarios):
    cpf = int(input("Informe seu CPF: "))
    usuario = filtar_usuario(cpf, usuarios)
    
    if usuario:
        print("\n=== Conta criada com sucesso! ===")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}
    
    print("Usuário não encontrado, fluxo de criação de conta encerrado!")


def listar_contas(contas):
    
    if contas == []:
        print("\nSEM CONTAS CADASTRADAS")
        return

    print("=" * 100)
    for conta in contas:
        linha = f"""
Agência: {conta["agencia"]}
Número Conta: {conta["numero_conta"]}
Usuário: {conta["usuario"]["nome"]}\n"""

    print(linha)

    print("=" * 100)


LIMITE_SAQUES_DIARIO = 3
LIMITE_SAQUE = 500

def main():

    AGENCIA = "0001"
    saldo = 1000.00
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        opcao = menu()

        if opcao == "d":
            deposito = float(input("Valor do depósito: R$"))
            
            saldo, extrato = depositar(saldo, deposito, extrato)

        elif opcao == "s":
            saque = float(input("Valor do saque: R$"))

            saldo, extrato, numero_saques = sacar(
                saldo=saldo,
                valor_saque=saque,
                extrato=extrato,
                numero_saques=numero_saques)

        elif opcao == "nu":
            criar_usuario(usuarios)
            
        elif opcao == "nc":
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)
            
            if conta:
                contas.append(conta)
        
        elif opcao == "lc":
            listar_contas(contas)
            
        elif opcao == "e":
            ver_extrato(saldo, extrato=extrato)
        
        elif opcao == "q":
            break

        else:
            print("Opção inválida, tente novamente")
            
main()