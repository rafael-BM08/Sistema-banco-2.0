

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def obter_nome(self):
        return self.nome

    def obter_idade(self):
        return self.idade


class Cliente(Pessoa):
    def __init__(self, nome, idade, conta):
        super().__init__(nome, idade)
        self.conta = conta


class Conta:
    def __init__(self, agencia, numero_conta, saldo):
        self.agencia = agencia
        self.numero_conta = numero_conta
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print(f"deposito feito de {valor}R$")

    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
            print(f"Saque feito de {valor}R$")
        else:
            print("Saldo insuficiente, Tente Novamente")


class ContaCorrente(Conta):
    def __init__(self, agencia, numero_conta, saldo, limite):
        super().__init__(agencia, numero_conta, saldo)
        self.limite = limite

    def sacar(self, valor):
        if self.saldo + self.limite >= valor:
            self.saldo -= valor
            print(f"saque de {valor:.2f}R$ foi realizado")
        else:
            print("Saldo insuficiente, Tente Novamente")
        return False


class poupança(Conta):
    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
            print(f"Saque feito de {valor}R$")
            return True
        return False


class Banco:
    def __init__(self, nome):
        self.nome = nome
        self.contas = []
        self.clientes = []
        self.agencias = []

    def adiconar_clientes(self, cliente):
        self.clientes.append(cliente)
        print()
        print(f"Cliente {cliente.nome} adicionado com sucesso")

    def adicionar_conta(self, conta):
        self.contas.append(conta)

    def adiconar_agencia(self, agencia):
        self.agencias.append(agencia)

    def autenticar_cliente(self, cliente, conta):
        if conta.agencia not in self.agencias:
            print("Agencia não existe")
            return False
        elif cliente not in self.clientes:
            print("Cliente não existe")
            return False
        elif conta not in self.contas:
            print("Conta não existe")
            return False
        return True

    def sacar(self, cliente, conta, valor):
        if self.autenticar_cliente(cliente, conta):
            return conta.sacar(valor)
        return False


def main():
    banco = Banco("Banco do rafasil")
    banco.adiconar_agencia(2020)

    conta1 = ContaCorrente(2020, 10, 15, 500)
    cliente1 = Cliente("Rafael", 3500, conta1)

    banco.adiconar_clientes(cliente1)
    banco.adicionar_conta(conta1)

    banco.sacar(cliente1, conta1, 500)
    banco.sacar(cliente1, conta1, 15000)

    conta1.depositar(50000)
    banco.sacar(cliente1, conta1, 15000)


if __name__ == "__main__":
    main()
