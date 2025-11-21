import streamlit as st
import pandas as pd
import sqlalchemy
import urllib
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, date
import numpy as np

# Configurar página
st.set_page_config(
    page_title="Dashboard de Acidentes - PR",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Configurar estilo do matplotlib
plt.style.use('default')
sns.set_palette("husl")

# Importar configuração do banco
try:
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
    from config.config import DB_CONFIG
except ImportError:
    st.error("❌ Arquivo config.py não encontrado! Copie config_example.py para config.py e preencha as credenciais.")
    st.stop()

@st.cache_data
def get_connection_string(cfg):
    """Criar string de conexão para SQL Server"""
    params = urllib.parse.quote_plus(
        f"DRIVER={{{cfg['driver']}}};SERVER={cfg['server']};DATABASE={cfg['database']};UID={cfg['uid']};PWD={cfg['pwd']};TrustServerCertificate=yes"
    )
    return f"mssql+pyodbc:///?odbc_connect={params}"

@st.cache_data
def load_data_from_db():
    """Carregar dados do SQL Server"""
    if not DB_CONFIG:
        st.error("Configuração do banco não encontrada")
        return None
    
    try:
        with st.spinner("🔄 Carregando dados do banco..."):
            conn_str = get_connection_string(DB_CONFIG)
            engine = sqlalchemy.create_engine(conn_str)
            
            query = """
            SELECT id_data_inversa, dia_semana, horario, uf, br, km, municipio, 
                   causa_acidente, tipo_acidente, classificacao_acidente, 
                   fase_dia, condicao_metereologica, tipo_pista,
                   tracado_via, tipo_veiculo, marca, ano_fabricacao_veiculo,
                   tipo_envolvido, estado_fisico, idade, sexo,
                   ilesos, feridos_leves, feridos_graves, mortos,
                   regional, uop
            FROM Dados_2023 WHERE uf='PR' 
            UNION ALL 
            SELECT id_data_inversa, dia_semana, horario, uf, br, km, municipio, 
                   causa_acidente, tipo_acidente, classificacao_acidente, 
                   fase_dia, condicao_metereologica, tipo_pista,
                   tracado_via, tipo_veiculo, marca, ano_fabricacao_veiculo,
                   tipo_envolvido, estado_fisico, idade, sexo,
                   ilesos, feridos_leves, feridos_graves, mortos,
                   regional, uop
            FROM Dados_2024 WHERE uf='PR'
            """
            
            df = pd.read_sql_query(query, engine)
            
            # Renomear coluna para manter compatibilidade
            df = df.rename(columns={'id_data_inversa': 'data_inversa'})
            
            # Processar dados
            df['data_inversa'] = pd.to_datetime(df['data_inversa'], errors='coerce')
            df['ano'] = df['data_inversa'].dt.year
            df['mes'] = df['data_inversa'].dt.month
            
            # Extrair hora do campo horario
            df['hora'] = pd.to_datetime(df['horario'], format='%H:%M', errors='coerce').dt.hour
            
            # Processar km
            df['km_num'] = pd.to_numeric(df['km'], errors='coerce')
            
            # Criar coluna de gravidade
            df['gravidade_acidente'] = df.apply(lambda row: 
                'Com mortos' if row['mortos'] > 0 
                else 'Com feridos graves' if row['feridos_graves'] > 0 
                else 'Com feridos leves' if row['feridos_leves'] > 0 
                else 'Sem vítimas', axis=1)
            
            # Criar bins de idade
            df['idade_bin'] = pd.cut(df['idade'], bins=[0, 17, 24, 34, 44, 59, 100], 
                                    labels=['0-17', '18-24', '25-34', '35-44', '45-59', '60+'])
            
            return df
            
    except Exception as e:
        st.error(f"Erro ao carregar dados: {str(e)}")
        return None

def build_acidentes(df):
    """Construir dataset de acidentes agregados"""
    if df is None or df.empty:
        return pd.DataFrame()
    
    try:
        result = df.groupby(['data_inversa', 'municipio', 'causa_acidente', 'classificacao_acidente']).agg({
            'mortos': 'sum',
            'feridos_leves': 'sum', 
            'feridos_graves': 'sum',
            'ilesos': 'sum',
            'gravidade_acidente': 'first',
            'fase_dia': 'first',
            'br': 'first'
        }).reset_index()
        
        return result
        
    except Exception as e:
        st.error(f"Erro ao processar acidentes: {e}")
        return pd.DataFrame()

# Título principal
st.title("🚗 Dashboard de Acidentes de Trânsito - Paraná")
st.markdown("---")

# Carregar dados
df_original = load_data_from_db()

if df_original is None:
    st.error("Não foi possível carregar os dados. Verifique a configuração do banco.")
    st.stop()

# Construir dataset de acidentes
df_acidentes = build_acidentes(df_original)

# KPIs principais
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total de Acidentes",
        f"{len(df_acidentes):,}"
    )

with col2:
    total_mortos = int(df_acidentes['mortos'].sum())
    st.metric(
        "Total de Mortos",
        f"{total_mortos:,}"
    )

with col3:
    total_feridos = int(df_acidentes['feridos_leves'].sum() + df_acidentes['feridos_graves'].sum())
    st.metric(
        "Total de Feridos",
        f"{total_feridos:,}"
    )

with col4:
    total_ilesos = int(df_acidentes['ilesos'].sum())
    st.metric(
        "Total de Ilesos",
        f"{total_ilesos:,}"
    )

st.markdown("---")

# Gráficos
if len(df_acidentes) == 0:
    st.warning("⚠️ Nenhum dado encontrado.")
else:
    # Layout de gráficos
    col1, col2 = st.columns(2)
    
    with col1:
        # Gráfico de pizza - Gravidade
        st.subheader("📊 Distribuição por Gravidade")
        gravidade_counts = df_acidentes['gravidade_acidente'].value_counts()
        
        fig1, ax1 = plt.subplots(figsize=(8, 6))
        colors = ['#ff6b6b', '#ffa500', '#4ecdc4', '#45b7d1']
        wedges, texts, autotexts = ax1.pie(gravidade_counts.values, labels=gravidade_counts.index, 
                                          autopct='%1.1f%%', colors=colors[:len(gravidade_counts)])
        ax1.set_title('Distribuição por Gravidade')
        st.pyplot(fig1)
    
    with col2:
        # Gráfico de pizza - Fase do dia
        st.subheader("🌅 Distribuição por Fase do Dia")
        fase_counts = df_acidentes['fase_dia'].value_counts()
        
        fig2, ax2 = plt.subplots(figsize=(8, 6))
        colors = ['#FFD700', '#FF8C00', '#4169E1', '#2E2E2E']
        wedges, texts, autotexts = ax2.pie(fase_counts.values, labels=fase_counts.index, 
                                          autopct='%1.1f%%', colors=colors[:len(fase_counts)])
        ax2.set_title('Distribuição por Fase do Dia')
        st.pyplot(fig2)
    
    # Gráfico de linha - Evolução temporal
    st.subheader("📈 Evolução Mensal dos Acidentes")
    df_acidentes['mes_ano'] = df_acidentes['data_inversa'].dt.to_period('M').astype(str)
    mes_counts = df_acidentes['mes_ano'].value_counts().sort_index()
    
    fig3, ax3 = plt.subplots(figsize=(12, 6))
    ax3.plot(mes_counts.index, mes_counts.values, marker='o', linewidth=2, markersize=6)
    ax3.set_title('Evolução Mensal dos Acidentes')
    ax3.set_xlabel('Mês/Ano')
    ax3.set_ylabel('Número de Acidentes')
    ax3.tick_params(axis='x', rotation=45)
    ax3.grid(True, alpha=0.3)
    plt.tight_layout()
    st.pyplot(fig3)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Top causas
        st.subheader("🚨 Top 10 Causas de Acidentes")
        causa_counts = df_acidentes['causa_acidente'].value_counts().head(10)
        causas_truncadas = [c[:30] + '...' if len(c) > 30 else c for c in causa_counts.index]
        
        fig4, ax4 = plt.subplots(figsize=(10, 8))
        bars = ax4.barh(range(len(causas_truncadas)), causa_counts.values)
        ax4.set_yticks(range(len(causas_truncadas)))
        ax4.set_yticklabels(causas_truncadas)
        ax4.set_xlabel('Número de Acidentes')
        ax4.set_title('Top 10 Causas de Acidentes')
        ax4.invert_yaxis()
        
        # Adicionar valores nas barras
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax4.text(width + 0.1, bar.get_y() + bar.get_height()/2, 
                    f'{int(width)}', ha='left', va='center')
        
        plt.tight_layout()
        st.pyplot(fig4)
    
    with col2:
        # Top municípios
        st.subheader("🏙️ Top 15 Municípios")
        municipio_counts = df_acidentes['municipio'].value_counts().head(15)
        
        fig5, ax5 = plt.subplots(figsize=(10, 8))
        bars = ax5.barh(range(len(municipio_counts.index)), municipio_counts.values)
        ax5.set_yticks(range(len(municipio_counts.index)))
        ax5.set_yticklabels(municipio_counts.index)
        ax5.set_xlabel('Número de Acidentes')
        ax5.set_title('Top 15 Municípios com Mais Acidentes')
        ax5.invert_yaxis()
        
        # Adicionar valores nas barras
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax5.text(width + 0.1, bar.get_y() + bar.get_height()/2, 
                    f'{int(width)}', ha='left', va='center')
        
        plt.tight_layout()
        st.pyplot(fig5)
    
    # Gráficos adicionais
    col1, col2 = st.columns(2)
    
    with col1:
        # Top veículos
        st.subheader("🚙 Top 10 Tipos de Veículos")
        veiculo_counts = df_original['tipo_veiculo'].value_counts().head(10)
        
        fig6, ax6 = plt.subplots(figsize=(10, 8))
        bars = ax6.barh(range(len(veiculo_counts.index)), veiculo_counts.values)
        ax6.set_yticks(range(len(veiculo_counts.index)))
        ax6.set_yticklabels(veiculo_counts.index)
        ax6.set_xlabel('Número de Registros')
        ax6.set_title('Top 10 Tipos de Veículos')
        ax6.invert_yaxis()
        
        # Adicionar valores nas barras
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax6.text(width + 0.1, bar.get_y() + bar.get_height()/2, 
                    f'{int(width)}', ha='left', va='center')
        
        plt.tight_layout()
        st.pyplot(fig6)
    
    with col2:
        # Distribuição por dias da semana
        st.subheader("📅 Acidentes por Dia da Semana")
        dia_counts = df_original['dia_semana'].value_counts()
        
        # Debug: mostrar os valores únicos para verificar o formato
        st.write("Valores únicos de dia_semana:", df_original['dia_semana'].unique())
        
        # Verificar se há dados
        if len(dia_counts) == 0:
            st.warning("Nenhum dado de dia da semana encontrado")
        else:
            # Ordenar os dias da semana - usar os valores reais do dataset
            ordem_dias = ['SEGUNDA-FEIRA', 'TERÇA-FEIRA', 'QUARTA-FEIRA', 'QUINTA-FEIRA', 'SEXTA-FEIRA', 'SÁBADO', 'DOMINGO']
            
            # Criar mapeamento mais flexível
            dia_mapping = {}
            for dia_real in dia_counts.index:
                dia_upper = str(dia_real).upper().strip()
                for dia_padrao in ordem_dias:
                    if dia_padrao in dia_upper or dia_upper in dia_padrao:
                        dia_mapping[dia_real] = dia_padrao
                        break
            
            # Se não conseguiu mapear, usar os dados originais
            if not dia_mapping:
                dia_counts_ordered = dia_counts
            else:
                # Ordenar usando o mapeamento
                dia_counts_ordered = pd.Series(dtype=int)
                for dia_padrao in ordem_dias:
                    for dia_real, dia_map in dia_mapping.items():
                        if dia_map == dia_padrao and dia_real in dia_counts:
                            dia_counts_ordered[dia_padrao] = dia_counts[dia_real]
                            break
                
                # Se ainda está vazio, usar dados originais
                if len(dia_counts_ordered) == 0:
                    dia_counts_ordered = dia_counts
            
            fig7, ax7 = plt.subplots(figsize=(10, 6))
            bars = ax7.bar(range(len(dia_counts_ordered.index)), dia_counts_ordered.values)
            ax7.set_xticks(range(len(dia_counts_ordered.index)))
            ax7.set_xticklabels([dia[:3] for dia in dia_counts_ordered.index], rotation=45)
            ax7.set_xlabel('Dia da Semana')
            ax7.set_ylabel('Número de Acidentes')
            ax7.set_title('Acidentes por Dia da Semana')
            
            # Adicionar valores nas barras
            for i, bar in enumerate(bars):
                height = bar.get_height()
                ax7.text(bar.get_x() + bar.get_width()/2., height + 0.1, 
                        f'{int(height)}', ha='center', va='bottom')
            
            plt.tight_layout()
            st.pyplot(fig7)

# Tabela de dados
st.markdown("---")
st.subheader("📋 Dados Detalhados")

if len(df_acidentes) > 0:
    # Mostrar estatísticas dos dados
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info(f"📊 **Total de registros:** {len(df_original):,}")
    
    with col2:
        st.info(f"🎯 **Acidentes únicos:** {len(df_acidentes):,}")
    
    with col3:
        periodo_dados = f"{df_original['data_inversa'].min().strftime('%d/%m/%Y')} - {df_original['data_inversa'].max().strftime('%d/%m/%Y')}"
        st.info(f"📅 **Período:** {periodo_dados}")
    
    # Tabela com os primeiros registros
    with st.expander("📋 Ver tabela detalhada dos acidentes", expanded=False):
        st.dataframe(
            df_acidentes.head(100)[['data_inversa', 'municipio', 'causa_acidente', 
                                   'classificacao_acidente', 'gravidade_acidente', 
                                   'mortos', 'feridos_graves', 'feridos_leves', 'ilesos']],
            use_container_width=True
        )
else:
    st.warning("Nenhum acidente encontrado nos dados.")

# Informações adicionais no rodapé
st.markdown("---")
st.markdown("📌 **Dashboard simplificado com matplotlib - sem filtros para visualização geral dos dados**")
st.markdown(f"🕐 **Última atualização:** {datetime.now().strftime('%d/%m/%Y %H:%M')}")