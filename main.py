import streamlit as st
import sqlite3
import pandas as pd
import os
from datetime import datetime

# ==============================================================================
# CONFIGURAÇÃO DE ARQUITETURA E PERSISTÊNCIA
# ==============================================================================
# Decisão de Design: Single-File Architecture
# Mantemos toda a lógica em um único arquivo para facilitar o deployment e 
# execução em ambientes controlados, minimizando dependências externas complexas.

def get_db_path():
    """
    Retorna o caminho absoluto para o banco de dados SQLite.
    Uso de os.path.abspath garante que o banco seja criado no diretório correto,
    independente de onde o script é executado (CWD).
    """
    db_name = "dataflow_architect.db"
    # Obtém o diretório onde o script main.py está localizado
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(current_dir, db_name)

def init_db():
    """
    Inicializa o esquema do banco de dados se não existir.
    Padrão 'Schema-on-Read/Write' simplificado para prototipagem rápida.
    """
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Criação da tabela de Ativos
    # Campos escolhidos para demonstrar tipagem variada (TEXT, REAL, DATETIME)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS assets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            asset_name TEXT NOT NULL,
            sector TEXT NOT NULL,
            estimated_value REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    return db_path

# ==============================================================================
# GERENCIAMENTO DE ESTADO (SESSION STATE)
# ==============================================================================
# O Streamlit reexecuta o script a cada interação. O st.session_state é crucial
# para persistir objetos ou configurações entre essas execuções.

if 'db_path' not in st.session_state:
    # Inicializa o DB na primeira execução da sessão
    st.session_state.db_path = init_db()

# ==============================================================================
# CAMADA DE DADOS (DATA ACCESS LAYER)
# ==============================================================================

def save_asset(name, sector, value):
    """
    Insere um novo registro no banco de dados.
    Utiliza Context Manager (with) para garantir fechamento da conexão.
    """
    try:
        with sqlite3.connect(st.session_state.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO assets (asset_name, sector, estimated_value)
                VALUES (?, ?, ?)
            ''', (name, sector, value))
            conn.commit()
        return True
    except Exception as e:
        st.error(f"Erro ao salvar dados: {e}")
        return False

def load_data():
    """
    Carrega os dados para visualização.
    Retorna um DataFrame pandas para integração nativa com st.dataframe.
    """
    try:
        conn = sqlite3.connect(st.session_state.db_path)
        df = pd.read_sql_query("SELECT * FROM assets ORDER BY created_at DESC", conn)
        conn.close()
        return df
    except Exception as e:
        st.error(f"Erro ao carregar dados: {e}")
        return pd.DataFrame()

# ==============================================================================
# INTERFACE DE USUÁRIO (FRONTEND)
# ==============================================================================

def main():
    st.set_page_config(page_title="DataFlow Architect v1.0", layout="wide")
    
    st.title("🏗️ DataFlow Architect v1.0")
    st.markdown("""
    > **Sistema de Gestão de Ativos Corporativos**
    > Demonstração de arquitetura resiliente com persistência local SQLite e interface reativa.
    """)
    
    st.divider()

    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("📥 Entrada de Dados")
        
        with st.form("asset_form"):
            name = st.text_input("Nome do Ativo", placeholder="Ex: Servidor Dell PowerEdge")
            sector = st.selectbox("Setor", ["TI", "Infraestrutura", "Logística", "Financeiro", "RH"])
            value = st.number_input("Valor Estimado (R$)", min_value=0.0, format="%.2f")
            
            submitted = st.form_submit_button("💾 Processar e Salvar")
            
            if submitted:
                if name and value > 0:
                    success = save_asset(name, sector, value)
                    if success:
                        st.success(f"Ativo '{name}' registrado com sucesso!")
                else:
                    st.warning("Por favor, preencha o nome e um valor válido.")

    with col2:
        st.subheader("📊 Visão Geral do Portfólio")
        
        # Botão de atualização manual (opcional, pois o submit já reexecuta, 
        # mas útil para ambientes multi-usuário simulados)
        if st.button("🔄 Atualizar Tabela"):
            st.rerun()
            
        df = load_data()
        
        if not df.empty:
            # Formatação visual da tabela
            st.dataframe(
                df, 
                use_container_width=True,
                column_config={
                    "created_at": st.column_config.DatetimeColumn("Data de Registro", format="DD/MM/YYYY HH:mm"),
                    "estimated_value": st.column_config.NumberColumn("Valor (R$)", format="R$ %.2f")
                },
                hide_index=True
            )
            
            # Métricas rápidas
            total_value = df['estimated_value'].sum()
            count_assets = len(df)
            
            m1, m2 = st.columns(2)
            m1.metric("Total de Ativos", count_assets)
            m2.metric("Valor Total em Custódia", f"R$ {total_value:,.2f}")
            
        else:
            st.info("Nenhum ativo registrado no banco de dados local.")

    st.divider()
    st.caption(f"📍 Caminho do Banco de Dados: `{st.session_state.db_path}`")
    st.caption("Desenvolvido para fins de demonstração de arquitetura de software.")

if __name__ == "__main__":
    main()
