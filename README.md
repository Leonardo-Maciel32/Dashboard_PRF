# � Dashboard PRF - Análise de Acidentes no Paraná

Sistema interativo profissional para análise de dados de acidentes de trânsito nas rodovias federais do Paraná, com design inspirado na identidade visual da Polícia Rodoviária Federal.

## 📋 Pré-requisitos

1. **Python 3.8+** instalado
2. **SQL Server** com o banco `Dados_PRF`
3. **Driver ODBC** para SQL Server

## 🚀 Instalação e Configuração

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2. Configurar Banco de Dados

1. Copie o arquivo de configuração:
   ```bash
   cp configuracao/config_example.py configuracao/config.py
   ```

2. Edite `configuracao/config.py` com suas credenciais:

**Para autenticação SQL Server:**
```python
DB_CONFIG = {
    'driver': 'ODBC Driver 17 for SQL Server',
    'server': 'localhost',  # ou seu servidor
    'database': 'Dados_PRF',
    'uid': 'sa',  # seu usuário
    'pwd': 'SuaSenha123',  # sua senha
    'port': 1433
}
```

**Para autenticação Windows:**
```python
DB_CONFIG = {
    'driver': 'ODBC Driver 17 for SQL Server',
    'server': 'localhost\\SQLEXPRESS',
    'database': 'Dados_PRF',
    'trusted_connection': 'yes'
}
```

### 3. Executar o Dashboard

```bash
streamlit run dashboard_interativo_tcc.py
```

## 📊 Funcionalidades

### 🎨 **Novidades Visuais - Design PRF**
- **Design Profissional**: Interface inspirada na identidade visual da PRF
- **Cores Institucionais**: Azul marinho, azul PRF e dourado
- **Background Gradient**: Fundo degradê com tema policial
- **Cards Interativos**: Métricas com hover effects e sombras
- **Sidebar Estilizada**: Filtros com design PRF personalizado
- **Badge PRF**: Emblema da corporação no sidebar

### 🔍 Filtros Dinâmicos Disponíveis
- **📅 Período**: Selecione data início e fim
- **🏙️ Localização**: Municípios e rodovias (BR)
- **⚠️ Gravidade**: Tipos de acidentes por gravidade  
- **🌅 Condições**: Fase do dia (manhã, tarde, noite, madrugada)
- **🚨 Causas**: Top 15 principais causas de acidentes
- **🚙 Veículos**: Top 10 tipos de veículos envolvidos
- **📅 Temporalidade**: Dias da semana

### 📈 Gráficos Interativos Profissionais
- **📊 KPIs Estilizados**: Cards coloridos com ícones (acidentes, mortos, feridos, ilesos)
- **🥧 Gráficos de Pizza**: Distribuição por gravidade e fase do dia
- **📈 Evolução Temporal**: Linha do tempo com picos e vales destacados
- **🔥 Heatmap**: Mapa de calor por hora e dia da semana
- **🏆 Rankings Dinâmicos**: Top causas, municípios e veículos com valores
- **📋 Análises Contextuais**: Insights baseados nos filtros aplicados

### 💾 Funcionalidades Avançadas
- **📥 Download CSV**: Exportação dos dados filtrados
- **🔄 Filtros em Tempo Real**: Gráficos atualizados instantaneamente
- **📱 Design Responsivo**: Funciona em diferentes tamanhos de tela
- **🎯 Análises Personalizadas**: Combine múltiplos filtros

## 🗃️ Estrutura do Banco

O sistema espera as seguintes tabelas no banco `Dados_PRF`:
- `Dados_2023`: Dados de acidentes de 2023
- `Dados_2024`: Dados de acidentes de 2024

### Campos Principais:
- `id_data_inversa`: Data do acidente
- `municipio`: Município do acidente
- `br`: Rodovia federal
- `causa_acidente`: Causa do acidente
- `classificacao_acidente`: Classificação
- `mortos`, `feridos_graves`, `feridos_leves`, `ilesos`: Vítimas
- `fase_dia`: Período do dia
- `dia_semana`: Dia da semana
- `tipo_veiculo`: Tipo de veículo envolvido

## 🛠️ Solução de Problemas

### Erro de Conexão com Banco
1. Verifique se o SQL Server está rodando
2. Confirme as credenciais em `configuracao/config.py`
3. Teste a conectividade com o banco

### Driver ODBC não encontrado
```bash
# Windows
# Baixe e instale: Microsoft ODBC Driver 17 for SQL Server

# Linux/Mac
sudo apt-get install unixodbc-dev  # Ubuntu/Debian
brew install unixodbc             # macOS
```

### Erro de Importação
```bash
pip install --upgrade -r requirements.txt
```

## 📁 Estrutura do Projeto

```
Dash_PRF/
├── configuracao/
│   ├── config_example.py    # Exemplo de configuração
│   └── config.py           # Suas credenciais (não versionado)
├── src/                    # (Para futuras expansões)
├── dashboard_interativo_tcc.py      # Dashboard principal
├── dashboard_matplotlib_sem_filtros.py  # Versão original
├── requirements.txt        # Dependências
├── README.md              # Este arquivo
└── .gitignore            # Arquivos ignorados pelo Git
```

## 🎓 Para o TCC

### Características do Sistema:
- **Filtros Dinâmicos**: Interface intuitiva para análise personalizada
- **Visualizações Interativas**: Gráficos que respondem aos filtros
- **Análise Temporal**: Evolução dos acidentes ao longo do tempo
- **Mapa de Calor**: Padrões por hora e dia da semana
- **Rankings Dinâmicos**: Top causas, municípios e veículos
- **Exportação de Dados**: Para análises adicionais
- **KPIs em Tempo Real**: Métricas atualizadas conforme filtros

### Tecnologias Utilizadas:
- **Python**: Linguagem principal
- **Streamlit**: Framework web para dashboards
- **Matplotlib/Seaborn**: Visualizações gráficas
- **Pandas**: Manipulação de dados
- **SQLAlchemy**: Conexão com banco de dados
- **SQL Server**: Banco de dados Microsoft

## 📞 Suporte

Em caso de problemas:
1. Verifique os logs no terminal
2. Confirme a configuração do banco
3. Teste a conexão separadamente
4. Verifique se todas as dependências estão instaladas

---
**Dashboard desenvolvido para TCC** - Análise interativa de acidentes nas rodovias federais do Paraná