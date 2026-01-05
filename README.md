# DataFlow Architect v1.0 🏗️

Este projeto é uma demonstração técnica de uma aplicação de gerenciamento de ativos com foco em arquitetura resiliente, persistência local e interface reativa. Desenvolvido para ilustrar boas práticas em engenharia de dados e desenvolvimento full-stack com Python.

## 🚀 Funcionalidades

- **Dashboard Interativo**: Interface moderna construída com Streamlit para entrada e visualização de dados.
- **Persistência Robusta**: Utilização de SQLite com gerenciamento de transações seguro.
- **Arquitetura Single-File**: Design simplificado para facilidade de deployment e execução (`main.py`).
- **Gestão de Estado**: Uso de `st.session_state` para manter a integridade da conexão e dados durante o ciclo de vida da aplicação.

## 🛠️ Stack Tecnológico

- **Linguagem**: Python 3.14.2
- **Frontend/Framework**: Streamlit
- **Banco de Dados**: SQLite3 (Nativo)
- **Manipulação de Dados**: Pandas

## 📋 Pré-requisitos

Certifique-se de ter o Python instalado. As dependências necessárias são:

```bash
pip install streamlit pandas
```

## 🏃‍♂️ Como Executar

1. Clone este repositório ou baixe o arquivo `main.py`.
2. Navegue até o diretório do projeto no seu terminal.
3. Execute o comando:

```bash
streamlit run main.py
```

O navegador abrirá automaticamente com o dashboard pronto para uso. O banco de dados `dataflow_architect.db` será criado automaticamente no mesmo diretório na primeira execução.

## 💡 Decisões de Arquitetura

- **Caminhos Absolutos**: Utilização de `os.path.abspath` para garantir que a persistência ocorra no local correto, independente do contexto de execução do shell.
- **Session State**: Implementação crítica para contornar o comportamento stateless padrão do Streamlit, garantindo que a referência ao banco de dados seja mantida.
- **Tratamento de Erros**: Blocos `try-except` na camada de acesso a dados para garantir a estabilidade da aplicação mesmo em falhas de I/O.

---
*Desenvolvido como parte de um portfólio de Engenharia de Software focado em Arquitetura de Dados.*
