# 🏦 Sistema Banco 2.0

## 📖 Sobre o Projeto

Evolução de um sistema bancário em **Python**, com um modelo orientado a objetos mais completo: o banco gerencia clientes, contas e agências, oferecendo dois tipos de conta — **conta corrente** (com limite de cheque especial) e **conta poupança**. O projeto foca em herança e polimorfismo, já que cada tipo de conta sobrescreve seu próprio comportamento de saque.

## 🚀 Funcionalidades

- Cadastro de clientes e vínculo com uma conta
- Cadastro de agências e contas dentro do banco
- Depósito e saque em conta
- Conta corrente com limite (permite saldo negativo até o limite definido)
- Conta poupança sem limite de cheque especial
- Autenticação simples do cliente/conta antes de operações (verifica se agência, cliente e conta existem e pertencem ao banco)

## 🛠️ Tecnologias Utilizadas

- Python 3 (apenas biblioteca padrão, com herança de classes)

## 📁 Estrutura do Projeto

```
Sistema-banco-2.0/
└── banco.py   # Classes Pessoa, Cliente, Conta, ContaCorrente, poupança e Banco
```

## ⚙️ Como Executar

```bash
python banco.py
```

O arquivo já traz, na função `main()`, um exemplo pronto: criação de um banco, uma agência, um cliente e uma conta corrente, seguido de algumas operações de saque e depósito para demonstrar o funcionamento.

## 💡 Possíveis evoluções

- Adicionar um menu interativo no terminal (hoje as operações estão fixas no código)
- Persistir clientes e contas em arquivo ou banco de dados
- Padronizar o retorno dos métodos de saque (atualmente `ContaCorrente.sacar` sempre retorna `False`, mesmo quando o saque é bem-sucedido)
- Adicionar extrato de movimentações por conta
