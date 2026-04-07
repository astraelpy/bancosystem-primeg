saldo = 0
limite = 500
extrato = []
numero_saques = 0
LIMITE_SAQUES = 3


def depositar(valor, saldo, extrato):
    if valor > 0:
        saldo += valor
        extrato.append(f"Depósito: R$ {valor:.2f}")
        print("Depósito realizado com sucesso.")
    else:
        print("Valor inválido.")
    
    return saldo, extrato


def sacar(valor, saldo, extrato, limite, numero_saques, LIMITE_SAQUES):

    if valor > saldo:
        print("Saldo insuficiente.")

    elif valor > limite:
        print("Valor excede o limite de saque.")

    elif numero_saques >= LIMITE_SAQUES:
        print("Número máximo de saques atingido.")

    elif valor > 0:
        saldo -= valor
        extrato.append(f"Saque: R$ {valor:.2f}")
        numero_saques += 1
        print("Saque realizado com sucesso.")

    else:
        print("Valor inválido.")

    return saldo, extrato, numero_saques


def mostrar_extrato(saldo, extrato):
    print("\n===== EXTRATO =====")

    if not extrato:
        print("Nenhuma movimentação.")

    else:
        for item in extrato:
            print(item)

    print(f"\nSaldo atual: R$ {saldo:.2f}")
    print("===================")


while True:

    menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

Escolha uma opção: """

    opcao = input(menu)

    if opcao == "d":

        valor = float(input("Valor do depósito: "))
        saldo, extrato = depositar(valor, saldo, extrato)

    elif opcao == "s":

        valor = float(input("Valor do saque: "))
        saldo, extrato, numero_saques = sacar(
            valor, saldo, extrato, limite, numero_saques, LIMITE_SAQUES
        )

    elif opcao == "e":
        mostrar_extrato(saldo, extrato)

    elif opcao == "q":
        print("Saindo do sistema...")
        break

    else:
        print("Operação inválida.")