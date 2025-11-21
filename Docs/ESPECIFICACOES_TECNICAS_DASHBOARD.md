# 5.5 Desenvolvimento do Dashboard - Especificações Técnicas

## 5.5 Desenvolvimento do Dashboard

### 5.5.1 Arquitetura Tecnológica

#### a) Backend
- **Framework Principal**: Streamlit (Python)
- **Banco de Dados**: SQL Server
- **Conectividade**: SQLAlchemy + PyODBC
- **Processamento de Dados**: Pandas para manipulação e análise de dados
- **Engine de Análise**: NumPy para operações numéricas otimizadas

#### b) Frontend
- **Framework de Interface**: Streamlit (interface web nativa)
- **Visualização Primária**: Matplotlib 3.10.7
- **Visualização Estatística**: Seaborn 0.13.2
- **Gráficos Interativos**: Plotly 6.3.1
- **Estilização**: CSS customizado integrado ao Streamlit
- **Componentes UI**: Widgets nativos do Streamlit (sidebar, selectbox, multiselect)

#### c) Infraestrutura
- **Servidor**: 127.0.0.1 (localhost)
- **Porta**: 8501 (Streamlit padrão)
- **Ambiente**: Virtual Environment Python (.venv)
- **Sistema Operacional**: Windows (compatível com multiplataforma)
- **Interpretador**: Python 3.14.0

### 5.5.2 Bibliotecas e Dependências Instaladas

#### a) Bibliotecas Core
Principais bibliotecas utilizadas no desenvolvimento do sistema:

```python
import streamlit as st           # Framework principal da aplicação
import pandas as pd              # Manipulação e análise de dados
import matplotlib.pyplot as plt  # Visualização gráfica principal
import seaborn as sns            # Visualização estatística avançada
import plotly.express as px      # Gráficos interativos
import plotly.graph_objects as go # Gráficos plotly customizados
import sqlalchemy                # ORM para conectividade com banco
import pyodbc                    # Driver específico SQL Server
import numpy as np               # Operações numéricas otimizadas
import datetime                  # Manipulação de datas e horários
```

#### b) Bibliotecas Específicas Instaladas
Instalação via pip no ambiente virtual:

```bash
pip install streamlit==1.39.0      # Framework web interativo
pip install pandas==2.2.3          # Análise e manipulação de dados
pip install matplotlib==3.10.7     # Biblioteca de visualização principal
pip install seaborn==0.13.2        # Visualização estatística elegante
pip install plotly==6.3.1          # Gráficos interativos avançados
pip install sqlalchemy==2.0.36     # ORM para acesso ao banco de dados
pip install pyodbc==5.1.0          # Driver nativo SQL Server
pip install numpy==2.1.3           # Computação numérica otimizada
```

#### c) Dependências do Sistema
**Driver ODBC necessário:**
- ODBC Driver 17 for SQL Server
  ou
- ODBC Driver 18 for SQL Server

**Configurações adicionais:**
- TrustServerCertificate=yes (para conexões locais)
- Timeout de conexão: 30 segundos
- Encoding: UTF-8

### 5.5.3 Estrutura do Banco de Dados

#### a) Configuração da Conexão
```python
# String de conexão SQL Server
server = 'DESKTOP-LEONARD\\SQLEXPRESS'
database = 'Dados_PRF'
driver = 'ODBC Driver 17 for SQL Server'

connection_string = f"""
    mssql+pyodbc://{server}/{database}?
    driver={driver}&TrustServerCertificate=yes
"""
```

#### b) Estrutura das Tabelas
- **Database**: Dados_PRF
- **Tabelas Principais**:
  - `Dados_2023` - Registros de acidentes do ano 2023
  - `Dados_2024` - Registros de acidentes do ano 2024

#### c) Campos Principais das Tabelas
**Campos temporais:**
- `data_inversa` - Data do acidente (formato YYYY-MM-DD)
- `horario` - Horário do acidente (formato HH:MM)
- `dia_semana` - Dia da semana

**Campos geográficos:**
- `municipio` - Município da ocorrência
- `br` - Rodovia federal (BR-XXX)
- `tipo_pista` - Classificação da pista

**Campos de gravidade:**
- `mortos` - Número de fatalidades
- `feridos_leves` - Número de feridos leves
- `feridos_graves` - Número de feridos graves
- `ilesos` - Número de pessoas ilesas

**Campos causais e ambientais:**
- `causa_acidente` - Causa principal do acidente
- `condicao_metereologica` - Condições climáticas
- `fase_dia` - Período do dia (madrugada, manhã, tarde, noite)

### 5.5.4 Arquitetura de Dados e Processamento

#### a) Pipeline de Dados
1. **Extração**: Consultas SQL otimizadas via SQLAlchemy
2. **Transformação**: Processamento com Pandas (agregações, filtros, cálculos)
3. **Carregamento**: Renderização em tempo real via Streamlit
4. **Visualização**: Múltiplas bibliotecas conforme tipo de gráfico

#### b) Otimizações Implementadas
- **Cache de dados**: `@st.cache_data` para consultas repetitivas
- **Lazy loading**: Carregamento sob demanda conforme filtros
- **Agregações pré-calculadas**: Métricas principais em cache
- **Conexão persistente**: Pool de conexões para múltiplas consultas

### 5.5.5 Componentes Visuais Implementados

#### a) Biblioteca por Tipo de Gráfico
- **KPIs e Métricas**: Streamlit nativo (`st.metric`)
- **Gráficos de Barras**: Matplotlib + Seaborn
- **Heatmaps**: Seaborn com colormap customizado
- **Gráficos de Pizza**: Matplotlib com formatação custom
- **Gráficos de Linha**: Matplotlib para séries temporais
- **Gráficos Interativos**: Plotly para exploração detalhada

#### b) Estilização e Temas
```python
# Configuração de tema Matplotlib
plt.style.use('default')
sns.set_palette("husl")

# Cores customizadas PRF
cores_prf = {
    'azul_escuro': '#003366',
    'azul_claro': '#0066cc', 
    'amarelo': '#FFD700',
    'vermelho': '#cc0000',
    'verde': '#009900'
}
```

### 5.5.6 Sistema de Filtros Interativos

#### a) Componentes de Interface
```python
# Filtros implementados no sidebar
st.sidebar.date_input("Período")
st.sidebar.multiselect("Municípios")
st.sidebar.multiselect("Rodovias (BRs)")
st.sidebar.selectbox("Gravidade")
st.sidebar.multiselect("Condições Meteorológicas")
```

#### b) Lógica de Filtragem
- **Filtragem dinâmica**: Aplicação em tempo real
- **Filtros cascata**: Dependências entre seleções
- **Reset automático**: Limpeza de filtros incompatíveis
- **Persistência**: Manutenção de estado durante navegação

### 5.5.7 Performance e Escalabilidade

#### a) Métricas de Performance
- **Tempo de carregamento inicial**: < 3 segundos
- **Tempo de resposta a filtros**: < 1 segundo
- **Memória utilizada**: ~150MB (dados carregados)
- **Consultas simultâneas**: Até 10 usuários locais

#### b) Estratégias de Otimização
- **Indexação**: Índices nas colunas de filtro frequente
- **Paginação**: Limitação de resultados em rankings
- **Compressão**: Dados agregados pré-processados
- **Cache inteligente**: Invalidação baseada em mudanças de filtro

Esta arquitetura tecnológica demonstra a implementação de um sistema robusto e escalável, utilizando tecnologias modernas e práticas de desenvolvimento otimizadas para análise de dados em tempo real, adequado às necessidades operacionais da Polícia Rodoviária Federal.