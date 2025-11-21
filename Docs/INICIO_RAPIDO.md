# 🚀 GUIA RÁPIDO - DASHBOARD TCC

## ⚡ Início Rápido (3 passos)

### 1️⃣ Configurar Banco de Dados
```bash
# Edite o arquivo com suas credenciais:
configuracao\config.py
```

### 2️⃣ Instalar e Testar
```bash
# Instalar dependências
pip install -r requirements.txt

# Testar conexão
python testar_conexao.py
```

### 3️⃣ Executar Dashboard
```bash
# Opção 1: Script automático
iniciar_dashboard.bat

# Opção 2: Comando direto
streamlit run dashboard_interativo_tcc.py
```

## 🔧 Configuração do Banco

### SQL Server com Usuário/Senha:
```python
DB_CONFIG = {
    'driver': 'ODBC Driver 17 for SQL Server',
    'server': 'localhost',      # SEU SERVIDOR
    'database': 'Dados_PRF',    
    'uid': 'sa',               # SEU USUÁRIO
    'pwd': 'SuaSenha123',      # SUA SENHA
    'port': 1433
}
```

### SQL Server com Autenticação Windows:
```python
DB_CONFIG = {
    'driver': 'ODBC Driver 17 for SQL Server',
    'server': 'localhost\\SQLEXPRESS',  # SEU SERVIDOR
    'database': 'Dados_PRF',
    'trusted_connection': 'yes'
}
```

## 📊 Estrutura Esperada do Banco

**Banco:** `Dados_PRF`
**Tabelas:** 
- `Dados_2023` (acidentes de 2023)
- `Dados_2024` (acidentes de 2024)

**Campos principais:**
- `id_data_inversa` - Data do acidente
- `uf` - Estado (deve conter 'PR')
- `municipio` - Município  
- `br` - Rodovia
- `causa_acidente` - Causa
- `mortos`, `feridos_graves`, `feridos_leves`, `ilesos` - Vítimas

## 🎯 Funcionalidades do Dashboard

### 🔍 Filtros Interativos:
- 📅 **Período**: Data início/fim
- 🏙️ **Localização**: Municípios e BRs
- ⚠️ **Gravidade**: Tipos de acidentes
- 🌅 **Condições**: Fase do dia
- 🚨 **Causas**: Principais causas
- 🚙 **Veículos**: Tipos envolvidos
- 📅 **Dias**: Dias da semana

### 📈 Visualizações:
- 📊 KPIs dinâmicos
- 🥧 Gráficos de pizza
- 📈 Evolução temporal
- 🔥 Mapa de calor (hora x dia)
- 📊 Rankings interativos
- 💾 Exportação CSV

## ❗ Solução de Problemas

### 🔴 Erro de Conexão:
1. Execute: `python testar_conexao.py`
2. Verifique se SQL Server está rodando
3. Confirme credenciais em `config.py`

### 🔴 Driver não encontrado:
- Instale: [Microsoft ODBC Driver 17 for SQL Server](https://docs.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server)

### 🔴 Módulo não encontrado:
```bash
pip install --upgrade -r requirements.txt
```

## 🎓 Para o TCC

**Características destacáveis:**
- Sistema web interativo
- Filtros dinâmicos em tempo real  
- Visualizações responsivas aos filtros
- Análise temporal de acidentes
- Padrões comportamentais (heatmap)
- Exportação de dados para análise
- Interface intuitiva e profissional

---
💡 **Dica:** Execute primeiro o `testar_conexao.py` para garantir que tudo está funcionando!