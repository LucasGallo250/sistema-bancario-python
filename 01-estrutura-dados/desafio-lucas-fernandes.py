from datetime import datetime


# (1) Classe que representa o cliente
class Cliente:
    def __init__(self, nome, cpf, data_nascimento, endereco):
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.endereco = endereco
        self.contas = []

    def adicionar_conta(self, conta):
        self.contas.append(conta)


# (2) Classe base da conta
class Conta:
    def __init__(self, numero, cliente):
        self.numero = numero
        self.cliente = cliente
        self.saldo = 0
        self.historico = Historico()

    # (3) Método de depósito com validação
    def depositar(self, valor):
        if valor <= 0:
            print("Valor inválido!")
            return False

        self.saldo += valor
        self.historico.adicionar("Depósito", valor)
        print("Depósito realizado!")
        return True

    # (4) Método de saque com validação
    def sacar(self, valor):
        if valor <= 0:
            print("Valor inválido!")
            return False

        if valor > self.saldo:
            print("Saldo insuficiente!")
            return False

        self.saldo -= valor
        self.historico.adicionar("Saque", valor)
        print("Saque realizado!")
        return True


# (5) Conta corrente com regras adicionais
class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques

    def sacar(self, valor):
        saques = self.historico.contar_saques()

        if valor > self.limite:
            print("Passou do limite por saque!")
            return False

        if saques >= self.limite_saques:
            print("Limite de saques atingido!")
            return False

        return super().sacar(valor)


# (6) Classe que representa uma transação individual
class Registro:
    def __init__(self, tipo, valor):
        self.tipo = tipo
        self.valor = valor
        self.data = datetime.now()


# (7) Classe que guarda o histórico de transações
class Historico:
    def __init__(self):
        self.registros = []

    def adicionar(self, tipo, valor):
        self.registros.append(Registro(tipo, valor))

    def contar_saques(self):
        return len([r for r in self.registros if r.tipo == "Saque"])


# (8) Classe principal que controla o sistema
class Banco:
    def __init__(self):
        self.clientes = []
        self.contas = []

    def buscar_cliente(self, cpf):
        for c in self.clientes:
            if c.cpf == cpf:
                return c
        return None

    # (9) Criação de cliente
    def criar_cliente(self):
        cpf = input("CPF: ")

        if self.buscar_cliente(cpf):
            print("Cliente já existe!")
            return

        nome = input("Nome: ")
        data = input("Nascimento: ")
        endereco = input("Endereço: ")

        cliente = Cliente(nome, cpf, data, endereco)
        self.clientes.append(cliente)

        print("Cliente criado!")

    # (10) Criação de conta
    def criar_conta(self):
        cpf = input("CPF do cliente: ")
        cliente = self.buscar_cliente(cpf)

        if not cliente:
            print("Cliente não encontrado!")
            return

        numero = len(self.contas) + 1
        conta = ContaCorrente(numero, cliente)

        self.contas.append(conta)
        cliente.adicionar_conta(conta)

        print("Conta criada!")

    # (11) Escolha de conta com tratamento de erro
    def escolher_conta(self, cliente):
        if not cliente.contas:
            print("Cliente não tem conta.")
            return None

        for i, conta in enumerate(cliente.contas):
            print(f"{i} - Conta {conta.numero}")

        try:
            escolha = int(input("Escolha: "))
            return cliente.contas[escolha]
        except (ValueError, IndexError):
            print("Escolha inválida!")
            return None

    # (12) Leitura segura de valor numérico
    def ler_valor(self, mensagem):
        try:
            return float(input(mensagem))
        except ValueError:
            print("Digite um número válido!")
            return None

    # (13) Operação de depósito
    def depositar(self):
        cpf = input("CPF: ")
        cliente = self.buscar_cliente(cpf)

        if not cliente:
            print("Cliente não encontrado!")
            return

        conta = self.escolher_conta(cliente)
        if not conta:
            return

        valor = self.ler_valor("Valor: ")
        if valor is None:
            return

        conta.depositar(valor)

    # (14) Operação de saque
    def sacar(self):
        cpf = input("CPF: ")
        cliente = self.buscar_cliente(cpf)

        if not cliente:
            print("Cliente não encontrado!")
            return

        conta = self.escolher_conta(cliente)
        if not conta:
            return

        valor = self.ler_valor("Valor: ")
        if valor is None:
            return

        conta.sacar(valor)

    # (15) Exibir extrato
    def extrato(self):
        cpf = input("CPF: ")
        cliente = self.buscar_cliente(cpf)

        if not cliente:
            print("Cliente não encontrado!")
            return

        conta = self.escolher_conta(cliente)
        if not conta:
            return

        print("\n===== EXTRATO =====")

        if not conta.historico.registros:
            print("Sem movimentações.")
        else:
            for r in conta.historico.registros:
                print(f"{r.tipo} - R$ {r.valor:.2f}")

        print(f"Saldo: R$ {conta.saldo:.2f}")
        print("===================")

    # (16) Listagem de contas
    def listar_contas(self):
        for conta in self.contas:
            print("------------------")
            print(f"Conta: {conta.numero}")
            print(f"Cliente: {conta.cliente.nome}")
            print(f"Saldo: {conta.saldo}")


# (17) Menu do sistema
def menu():
    print("""
[d] Depositar
[s] Sacar
[e] Extrato
[nc] Nova conta
[nu] Novo cliente
[lc] Listar contas
[q] Sair
""")
    return input("Escolha: ")


# (18) Execução principal
def main():
    banco = Banco()

    while True:
        op = menu()

        if op == "d":
            banco.depositar()
        elif op == "s":
            banco.sacar()
        elif op == "e":
            banco.extrato()
        elif op == "nu":
            banco.criar_cliente()
        elif op == "nc":
            banco.criar_conta()
        elif op == "lc":
            banco.listar_contas()
        elif op == "q":
            break
        else:
            print("Opção inválida!")


main()