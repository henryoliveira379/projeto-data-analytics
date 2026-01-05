# 🏛️ DataFlow Architect v1.0

> **Status do Projeto:** Concluído ✅

O **DataFlow Architect** é um sistema de gerenciamento e análise de ativos desenvolvido para demonstrar a integração entre interfaces reativas e persistência de dados SQL. O projeto foca em resolver desafios comuns de desenvolvimento, como gestão de estado e resiliência de diretórios.

---

## 🚀 Funcionalidades Principais

* **Dashboard Executivo**: Interface moderna construída com Streamlit para entrada e análise de dados.
* **Persistência SQL**: Engine de banco de dados SQLite integrada para armazenamento permanente.
* **Arquitetura Resiliente**: Código estruturado para evitar conflitos de diretórios sincronizados (como OneDrive).
* **Tratamento de Dados**: Processamento em tempo real com Pandas para exibição em tabelas dinâmicas.

---

## 🛠️ Stack Tecnológica

| Componente | Tecnologia |
| :--- | :--- |
| **Linguagem** | Python 3.14.2 |
| **Frontend** | Streamlit |
| **Backend** | SQLite3 |
| **Análise** | Pandas |
| **IDE** | Trae (AI-Native) |

---

## 📥 Instalação e Execução

Para rodar este projeto localmente, siga os passos abaixo:

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/henryoliveira379/projeto-data-analytics.git](https://github.com/henryoliveira379/projeto-data-analytics.git)

2. **Acesse a pasta do projeto:**
   cd projeto-data-analytics

3. **Instale as dependências necessárias:**
   python -m pip install streamlit pandas

4. **Inicie a aplicação:**
   python -m streamlit run main.py

## 🧠 Engenharia e Soluções
• Este projeto foi um campo de testes para soluções de engenharia de software, incluindo:

## Singleton Pattern:
• Garantia de que a conexão com o banco de dados seja única durante a sessão do usuário.

## Absolute Path Management:
• Uso da biblioteca os para mapear diretórios e evitar erros de ModuleNotFoundError.

## 👤 Autor
Desenvolvido por Henrique Oliveira. Conecte-se comigo para trocarmos experiências sobre dados e desenvolvimento!

Session State Handling: Persistência de objetos na memória do navegador para evitar o erro NameError em reloads.
