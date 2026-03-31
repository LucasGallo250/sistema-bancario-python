# 🏦 Sistema Bancário em Python

## 📝 Resumo do Projeto
O **Sistema Bancário em Python** é uma aplicação de linha de comando (CLI) que eu desenvolvi para colocar em prática a **Programação Orientada a Objetos (POO)**. O foco aqui foi usar conceitos reais como herança, encapsulamento e polimorfismo para criar algo que simulasse um banco de verdade.

Este projeto faz parte do desafio do curso **Luizalabs - Back-end com Python da DIO**, e serve para mostrar como organizar a lógica de um sistema financeiro de forma limpa.

---

## ⚖️ Problema Resolvido
Muita gente sabe fazer o código funcionar, mas poucos sabem como **estruturar o código** para que ele não quebre ou fique bagunçado. Esse sistema resolve isso:

- Validação de dados: Se você digitar uma letra onde deveria ser um número, o sistema não "morre".
- Regras de Negócio: Controle de limite de saque (R$ 500) e limite de 3 saques por dia.
- Histórico Real: Todas as transações são salvas com data e hora.

---

## Público-Alvo
- Estudantes de Python que querem ver POO na prática.
- Pessoas interessadas em desenvolvimento de sistemas financeiros simulados  
- Quem quer aprender validações, encapsulamento e organização de código  

---

## ⚡ Funcionalidades Principais
- **Cadastro de Usuários:** Registro de Pessoa Física com CPF único.
- **Contas Correntes:** Criação de contas vinculadas ao CPF do cliente.
- **Depósitos:** Sem limites de valor, direto no saldo.
- **Saques:** Com trava de segurança (máximo R$ 500 por vez e 3 vezes ao dia).
- **Extrato:** Um relatório bonitinho com todas as entradas e saídas.
- **Menu Interativo:** Fácil de usar e direto ao ponto.
- Validações robustas de entradas para evitar erros com letras ou valores inválidos  

---

## 🏗️ Arquitetura do Código
O sistema é estruturado de forma modular, com separação clara entre lógica de negócios e interface:  

**Classes principais:**

| Componente | Descrição |
|------------|-----------|
| `Cliente` | Representa um usuário do banco e armazena suas contas |
| `PessoaFisica` | Especialização de `Cliente`, com nome, CPF e data de nascimento |
| `Conta` | Classe base de contas bancárias, com saldo, agência e histórico |
| `ContaCorrente` | Herda de `Conta`, aplicando limites de saque e quantidade de transações |
| `Historico` | Armazena todas as transações realizadas pelo cliente |
| `Transacao` | Classe abstrata para garantir consistência de saques e depósitos |
| `Saque` / `Deposito` | Implementações concretas de `Transacao`, registrando operações no histórico |

**Fluxo de execução:**  
O arquivo `desafio-lucas-fernandes.py` orquestra toda a aplicação, oferecendo um **menu interativo** para o usuário realizar operações financeiras, criar clientes e contas, visualizar extratos e listar contas existentes.

---

## 📊 Exemplos de Uso

### **1. Criando um Cliente e Conta:**
- => nu (Novo Usuário)
- **Informe o CPF:** `12345678900`
- **Nome:** `Lucas Fernandes`
- **Saída:** `=== Cliente criado com sucesso! ===`

- => nc (Nova Conta)
- **CPF do cliente:** `12345678900`
- **Saída:** `=== Conta 0001 criada para Lucas Fernandes! ===`

### **Fazendo um Depósito e Saque:**
- => d (Depósito)
- **Valor do depósito:** `1000`
- **Saída:** `=== Depósito realizado com sucesso! ===`
- => s (Saque)
- **Valor do depósito:** `200`
- **Saída:** `=== Saque realizado com sucesso! ===`

### **Visualizando o Extrato:**

```plaintext
================ EXTRATO ================
2026-03-30 21:50: Deposito: R$ 1000.00
2026-03-30 21:55: Saque: R$ 200.00

Saldo Atual: R$ 800.00
=========================================
```

---

🚀 Como Rodar o Projeto
1. **Clone o repositório:**
```bash
git clone [https://github.com/seu-usuario/sistema-bancario-python.git]
```

2. **Configure Ambiente Virtual (Recomendado):**
```bash
python -m venv venv
# No Windows:
.\venv\Scripts\activate
# No Linux/Mac:
source venv/bin/activate
```
  
3. **Entre na pasta e execute:**
```bash
python desafio-lucas-fernandes.py
```

---

## ⚙️ Tecnologias e Conceitos
- **Python 3.14.0**
- **Programação Orientada a Objetos (POO):** Herança, Polimorfismo e Abstração.
- **Biblioteca datetime:** Para registrar o horário das transações.
- **Tratamento de Erros:** Para o sistema ser robusto.

---

## 📜 Licença

Este projeto está sob a licença MIT. Sinta-se à vontade para utilizar, estudar e modificar o código.

---

## 👨‍💻 Autor

### Lucas Fernandes

Analista Contábil & Analista de Dados | Foco em Automação e BI

Com 14 anos de trajetória no Magazine Luiza, dedico minha carreira a unir o rigor da contabilidade com a agilidade da tecnologia. Atualmente, foco em transformar grandes volumes de dados brutos em inteligência estratégica, utilizando programação e ferramentas de análise para otimizar processos e garantir a precisão dos resultados.

No que eu atuo:

- 📊 **Análise & BI:** Criação de dashboards gerenciais (Power BI, Looker Studio e Tableau).
- ⚙️ **Automação:** Desenvolvimento de scripts (SQL, Python e Google Apps Scripts) para eliminação de tarefas manuais.
- 🧠 **IA & Eficiência:** Aplicação de IA Generativa para ganho de produtividade em dados.
- 💼 **Vivência Contábil:** Experiência em fechamento de Lucro Bruto e Controladoria.

🤟 **PCD Auditivo | Usuário de Implante Coclear**

*(Me comunico oralmente com clareza; para acessibilidade, utilizo leitura labial e legendas).*

📍 Franca - SP | © 2026 Lucas Fernandes – Todos os direitos reservados

🌐 [LinkedIn](https://www.linkedin.com/in/lucas-gallo-pcd/)


---

