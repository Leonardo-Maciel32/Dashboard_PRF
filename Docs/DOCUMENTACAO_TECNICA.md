# 🛠️ Documentação Técnica dos Gráficos - Dashboard PRF

**Guia Técnico para Desenvolvedores**  
*Sistema de Análise de Acidentes PRF-PR*

---

## 📋 Índice Técnico

1. [Arquitetura Geral](#-arquitetura-geral)
2. [Funções de Plotagem](#-funções-de-plotagem)
3. [Estrutura de Dados](#-estrutura-de-dados)
4. [Configurações Matplotlib](#-configurações-matplotlib)
5. [Tratamento de Erros](#-tratamento-de-erros)
6. [Performance e Otimização](#-performance-e-otimização)

---

## 🏗️ Arquitetura Geral

### Fluxo de Dados
```
SQL Server → SQLAlchemy → Pandas DataFrame → Filtros → Matplotlib/Seaborn → Streamlit
```

### Dependências Principais
```python
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlalchemy
import numpy as np
```

### Estrutura de Arquivos
```
dashboard_interativo_tcc.py    # Arquivo principal
├── Funções de Conexão DB     # load_data_from_db()
├── Funções de Filtros        # apply_filters(), build_sidebar_filters()
├── Funções de KPIs          # create_kpis()
├── Funções de Plotagem      # plot_*()
└── Função Principal         # main()
```

---

## 📊 Funções de Plotagem

### 1. Funções Utilitárias Base

#### `plot_pie_chart(data, title, colors=None)`
```python
def plot_pie_chart(data, title, colors=None):
    """Criar gráfico de pizza"""
    fig, ax = plt.subplots(figsize=(8, 6))
    if colors is None:
        colors = sns.color_palette("husl", len(data))
    
    wedges, texts, autotexts = ax.pie(
        data.values, 
        labels=data.index, 
        autopct='%1.1f%%', 
        colors=colors,
        startangle=90
    )
    
    # Melhorar aparência
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
    return fig
```

**Uso**: Gráficos de proporção (fins de semana vs úteis)  
**Parâmetros**:
- `data`: pandas.Series com índices como labels e valores como dados
- `title`: String do título
- `colors`: Lista opcional de cores

#### `plot_bar_chart(data, title, horizontal=True, show_values=True)`
```python
def plot_bar_chart(data, title, horizontal=True, show_values=True):
    """Criar gráfico de barras"""
    fig, ax = plt.subplots(figsize=(10, 8))
    
    if horizontal:
        bars = ax.barh(range(len(data)), data.values, color=sns.color_palette("husl", len(data)))
        # ... configurações horizontais
    else:
        bars = ax.bar(range(len(data)), data.values, color=sns.color_palette("husl", len(data)))
        # ... configurações verticais
    
    return fig
```

**Uso**: Rankings, comparações categóricas  
**Parâmetros**:
- `horizontal`: Boolean para orientação
- `show_values`: Boolean para mostrar valores nas barras

### 2. Funções Específicas de Análise

#### `plot_time_series(df)`
**Funcionalidade**: Evolução temporal mensal
```python
def plot_time_series(df):
    df_temp = df.copy()
    df_temp['mes_ano'] = df_temp['data_inversa'].dt.to_period('M')
    serie_temporal = df_temp.groupby('mes_ano').size().reset_index(name='count')
    # ... plotagem com scatter para max/min
```

#### `plot_heatmap_horas_dias(df)`
**Funcionalidade**: Mapa de calor 24h x 7 dias
```python
def plot_heatmap_horas_dias(df):
    # Validações de dados
    if len(df) == 0 or 'hora' not in df.columns:
        return fig_erro
    
    # Limpeza de dados de hora
    df_limpo = df.copy()
    df_limpo['hora'] = pd.to_numeric(df_limpo['hora'], errors='coerce')
    df_limpo = df_limpo[(df_limpo['hora'] >= 0) & (df_limpo['hora'] <= 23)]
    
    # Criação da matriz pivot
    matriz = contagem.pivot_table(values='acidentes', index='dia_semana', columns='hora', fill_value=0)
    
    # Plotagem com imshow
    im = ax.imshow(matriz.values, cmap='YlOrRd', aspect='auto', interpolation='nearest')
```

### 3. Funções de Análise Complexa

#### `plot_comparativo_2023_2024(df)`
**Funcionalidade**: Comparação anual com variação percentual
```python
def plot_comparativo_2023_2024(df):
    # Separar por ano
    df_2023 = df[df['ano'] == 2023]
    df_2024 = df[df['ano'] == 2024]
    
    # Cálculo de variação percentual
    if total_2023 > 0:
        variacao = ((total_2024 - total_2023) / total_2023) * 100
    
    # Gráfico duplo: barras + linha
    bars1 = ax.bar([i - width/2 for i in x], df_comp['acidentes_2023'], width, label='2023')
    bars2 = ax.bar([i + width/2 for i in x], df_comp['acidentes_2024'], width, label='2024')
    ax2 = ax.twinx()  # Segundo eixo Y
    line = ax2.plot(x, df_comp['variacao_percentual'], color='red', marker='o')
```

---

## 📊 Estrutura de Dados

### DataFrame Principal
```python
# Colunas principais após processamento
df.columns = [
    'data_inversa',      # datetime64: Data do acidente
    'dia_semana',        # string: Segunda-feira, Terça-feira...
    'horario',          # string: HH:MM
    'hora',             # int: Hora extraída (0-23)
    'uf',               # string: 'PR'
    'br',               # string: Número da rodovia
    'km',               # float: Quilometragem
    'municipio',        # string: Nome do município
    'causa_acidente',   # string: Causa principal
    'tipo_acidente',    # string: Colisão, capotamento, etc.
    'classificacao_acidente', # string: Com/sem vítimas
    'fase_dia',         # string: Manhã, tarde, noite, madrugada
    'condicao_metereologica', # string: Céu claro, chuva, etc.
    'tipo_pista',       # string: Simples, dupla, etc.
    'tipo_veiculo',     # string: Categoria do veículo
    'idade',            # int: Idade do envolvido
    'sexo',             # string: Masculino/Feminino
    'mortos',           # int: Número de mortos
    'feridos_leves',    # int: Número de feridos leves
    'feridos_graves',   # int: Número de feridos graves
    'ilesos',           # int: Número de ilesos
    'ano',              # int: 2023 ou 2024
    'mes',              # int: 1-12
    'gravidade_acidente', # string: Com mortos, Com feridos, etc.
    'faixa_etaria'      # string: 0-17, 18-24, etc.
]
```

### Processamento de Dados

#### Extração de Hora
```python
def extrair_hora_segura(horario_str):
    try:
        if pd.isna(horario_str) or horario_str is None:
            return None
        
        horario_str = str(horario_str).strip()
        
        if ':' in horario_str:
            hora_parts = horario_str.split(':')
            hora = int(float(hora_parts[0]))
            return hora if 0 <= hora <= 23 else None
        
        try:
            hora = int(float(horario_str))
            return hora if 0 <= hora <= 23 else None
        except:
            return None
    except Exception:
        return None
```

#### Categorização de Faixa Etária
```python
df['faixa_etaria'] = pd.cut(df['idade'], 
                           bins=[0, 17, 24, 34, 44, 59, 100], 
                           labels=['0-17', '18-24', '25-34', '35-44', '45-59', '60+'],
                           include_lowest=True)
```

#### Gravidade do Acidente
```python
df['gravidade_acidente'] = df.apply(lambda row: 
    'Com mortos' if row['mortos'] > 0 
    else 'Com feridos graves' if row['feridos_graves'] > 0 
    else 'Com feridos leves' if row['feridos_leves'] > 0 
    else 'Sem vítimas', axis=1)
```

---

## 🎨 Configurações Matplotlib

### Configuração Global
```python
plt.style.use('default')
sns.set_palette("husl")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'
```

### Paletas de Cores Padrão
```python
# Seaborn palettes utilizadas:
sns.color_palette("husl", n_colors)        # Cores variadas e vibrantes
sns.color_palette("Reds_r", n_colors)     # Gradiente vermelho (mortes)
sns.color_palette("viridis", n_colors)    # Paleta científica
```

### Estilos Customizados
```python
# Títulos
ax.set_title(title, fontsize=16, fontweight='bold', pad=20)

# Labels
ax.set_xlabel('Label', fontsize=12)
ax.set_ylabel('Label', fontsize=12)

# Grid
ax.grid(True, alpha=0.3)

# Rotação de labels
ax.tick_params(axis='x', rotation=45)
```

---

## ⚠️ Tratamento de Erros

### Padrão de Tratamento
```python
def plot_function(df):
    try:
        # Validação inicial
        if len(df) == 0 or 'coluna_necessaria' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 8))
            ax.text(0.5, 0.5, 'Dados insuficientes', 
                   ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Processamento principal
        # ...
        
        return fig
        
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 8))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', 
               ha='center', va='center', transform=ax.transAxes)
        return fig
```

### Validações Comuns
```python
# Dados nulos ou vazios
df_limpo = df.dropna(subset=['coluna_critica'])

# Valores numéricos válidos
df['coluna'] = pd.to_numeric(df['coluna'], errors='coerce')
df = df.dropna(subset=['coluna'])

# Filtros de range
df = df[(df['hora'] >= 0) & (df['hora'] <= 23)]

# Mínimo de registros para relevância estatística
if len(dados_agrupados) < 10:
    return fig_erro
```

---

## ⚡ Performance e Otimização

### Cache de Dados
```python
@st.cache_data
def load_data_from_db():
    # Carregamento otimizado do banco
    pass

@st.cache_data
def get_connection_string(cfg):
    # Cache da string de conexão
    pass
```

### Otimizações de Queries
```python
# Query unificada para ambas as tabelas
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
SELECT [mesmas_colunas]
FROM Dados_2024 WHERE uf='PR'
"""
```

### Limitação de Dados para Visualização
```python
# Top N para evitar gráficos poluídos
top_causas = df['causa_acidente'].value_counts().head(15).index.tolist()
top_municipios = mortes_municipio.head(10)

# Filtros de relevância estatística
acidente_stats = acidente_stats[acidente_stats['Total_Acidentes'] >= 10]
municipio_stats = municipio_stats[municipio_stats['Total_Acidentes'] >= 50]
```

### Otimização de Renderização
```python
# Figsize otimizado para Streamlit
fig, ax = plt.subplots(figsize=(14, 8))  # Padrão para gráficos grandes
fig, ax = plt.subplots(figsize=(10, 6))  # Padrão para gráficos médios

# Tight layout para melhor uso do espaço
plt.tight_layout()

# DPI otimizado (configurado automaticamente pelo Streamlit)
```

---

## 🔧 Manutenção e Debugging

### Logs de Debug
```python
# Para debugs locais (remover em produção)
print(f"DataFrame shape: {df.shape}")
print(f"Colunas disponíveis: {df.columns.tolist()}")
print(f"Dados nulos: {df.isnull().sum()}")
```

### Testes de Funções
```python
# Testar com DataFrame vazio
df_vazio = pd.DataFrame()
fig = plot_function(df_vazio)

# Testar com dados mínimos
df_teste = pd.DataFrame({'col1': [1, 2, 3], 'col2': ['A', 'B', 'C']})
fig = plot_function(df_teste)
```

### Monitoramento de Performance
```python
import time

start_time = time.time()
# ... código da função
end_time = time.time()
print(f"Função executada em {end_time - start_time:.2f} segundos")
```

---

## 📝 Convenções de Código

### Nomenclatura
- **Funções**: `plot_nome_descritivo()`
- **Variáveis**: `nome_variavel` (snake_case)
- **DataFrames**: `df_descricao`
- **Figuras**: `fig, ax = plt.subplots()`

### Estrutura de Função Padrão
```python
def plot_nome_funcao(df):
    """Descrição clara da funcionalidade"""
    try:
        # 1. Validações iniciais
        if validacao_falha:
            return figura_erro
        
        # 2. Processamento de dados
        dados_processados = processar_dados(df)
        
        # 3. Criação da figura
        fig, ax = plt.subplots(figsize=(x, y))
        
        # 4. Plotagem
        ax.plot(...) # ou bar, scatter, etc.
        
        # 5. Configurações visuais
        ax.set_title(...)
        ax.set_xlabel(...)
        ax.set_ylabel(...)
        ax.grid(...)
        
        # 6. Ajustes finais
        plt.tight_layout()
        return fig
        
    except Exception as e:
        return figura_erro_com_mensagem(str(e))
```

### Comentários
```python
# Comentário de linha única para explicações rápidas

"""
Comentário de bloco para:
- Lógicas complexas
- Algoritmos específicos  
- Documentação de parâmetros
"""

# TODO: Melhorias futuras
# FIXME: Problemas conhecidos
# NOTE: Informações importantes
```

---

## 🚀 Extensibilidade

### Adicionando Novos Gráficos
1. Criar função `plot_novo_grafico(df)`
2. Seguir padrão de tratamento de erros
3. Adicionar chamada no `main()`
4. Testar com diferentes filtros
5. Documentar funcionalidade

### Modificando Gráficos Existentes
1. Manter compatibilidade com filtros
2. Preservar tratamento de erros
3. Testar com dados edge-case
4. Atualizar documentação

### Integrações Futuras
- **Plotly**: Para gráficos interativos
- **Folium**: Para mapas geográficos
- **Dash**: Para dashboards mais complexos

---

*Documentação Técnica - Dashboard PRF*  
*Versão: 1.0 | Data: Outubro 2025*  
*Contato Técnico: Equipe TI PRF-PR*