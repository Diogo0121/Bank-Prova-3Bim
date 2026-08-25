import json
from datetime import datetime

try:
    with open("contas.json", "r", encoding="utf-8") as f:
        contas = json.load(f)
except FileNotFoundError:
    contas = {}


def criar_conta():
    numero = input("Número da conta: ")
    nome = input("Nome: ")
    pin = input("Crie um PIN de 4 dígitos: ")

    contas[numero] = {
        "titular": nome,
        "saldo": 0.0,
        "pin": pin,
        "historico": [],
        "saques": []
    }

    print("✓ Conta criada!")


def depositar(conta, valor):
    if valor <= 0:
        print("✗ Valor inválido.")
        return

    conta["saldo"] += valor
    conta["historico"].append(f"Depósito: R$ {valor:.2f}")

    print(f"✓ Depósito realizado. Saldo: R$ {conta['saldo']:.2f}")


def sacar(conta, valor):
    if valor <= 0:
        print("✗ Valor inválido.")
        return

    pin = input("Digite seu PIN: ")

    if pin != conta["pin"]:
        print("✗ PIN incorreto.")
        return

    if valor > conta["saldo"]:
        print("✗ Saldo insuficiente.")
        return

    hoje = datetime.now().strftime("%Y-%m-%d")
    total_hoje = 0

    for saque in conta["saques"]:
        if saque["data"] == hoje:
            total_hoje += saque["valor"]

    if total_hoje + valor > 1000:
        print("✗ Limite diário de R$ 1000 excedido.")
        return

    conta["saldo"] -= valor

    conta["saques"].append({
        "data": hoje,
        "valor": valor
    })

    conta["historico"].append(f"Saque: R$ {valor:.2f}")

    print(f"✓ Saque realizado. Saldo: R$ {conta['saldo']:.2f}")


def juros(conta):
    rendimento = conta["saldo"] * 0.005
    conta["saldo"] += rendimento

    conta["historico"].append(
        f"Juros de 0,5%: R$ {rendimento:.2f}"
    )

    print(f"✓ Juros aplicados. Saldo: R$ {conta['saldo']:.2f}")


def transferir(conta, numero_destino, valor):
    if numero_destino not in contas:
        print("✗ Conta não encontrada.")
        return

    if valor <= 0:
        print("✗ Valor inválido.")
        return

    if valor > conta["saldo"]:
        print("✗ Saldo insuficiente.")
        return

    pin = input("Digite seu PIN: ")

    if pin != conta["pin"]:
        print("✗ PIN incorreto.")
        return

    conta["saldo"] -= valor
    contas[numero_destino]["saldo"] += valor

    conta["historico"].append(
        f"Transferência para {numero_destino}: R$ {valor:.2f}"
    )

    contas[numero_destino]["historico"].append(
        f"Transferência recebida: R$ {valor:.2f}"
    )

    print("✓ Transferência realizada!")


def extrato(conta):
    print(f"\n--- EXTRATO DE {conta['titular'].upper()} ---")

    if not conta["historico"]:
        print("Nenhuma movimentação ainda.")
    else:
        for movimento in conta["historico"]:
            print(movimento)

    print(f"Saldo atual: R$ {conta['saldo']:.2f}")


print("--- BEM-VINDO AO PYBANK ---")

while True:

    print("\n[1] Criar conta")
    print("[2] Entrar na conta")
    print("[3] Guardar e sair")

    opcao = input("Escolha: ")

    if opcao == "1":

        criar_conta()

    elif opcao == "2":

        numero = input("Número da conta: ")

        if numero not in contas:
            print("✗ Conta não encontrada.")
            continue

        conta = contas[numero]

        print(f"Bem-vindo, {conta['titular']}!")

        while True:

            print(f"\nSaldo: R$ {conta['saldo']:.2f}")

            print("[1] Depositar")
            print("[2] Sacar")
            print("[3] Extrato")
            print("[4] Juros 0,5%")
            print("[5] Transferir")
            print("[6] Voltar")

            escolha = input("Escolha: ")

            if escolha == "1":

                valor = float(input("Valor: R$ "))
                depositar(conta, valor)

            elif escolha == "2":

                valor = float(input("Valor: R$ "))
                sacar(conta, valor)

            elif escolha == "3":

                extrato(conta)

            elif escolha == "4":

                juros(conta)

            elif escolha == "5":

                destino = input("Conta de destino: ")
                valor = float(input("Valor: R$ "))

                transferir(conta, destino, valor)

            elif escolha == "6":

                break

            else:

                print("✗ Opção inválida.")

    elif opcao == "3":

        with open("contas.json", "w", encoding="utf-8") as f:
            json.dump(contas, f, ensure_ascii=False, indent=2)

        print("✓ Contas salvas!")
        print("Até logo!")
        break

    else:

        print("✗ Opção inválida.")