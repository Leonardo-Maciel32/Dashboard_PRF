# 🔄 Guia para Trocar Configurações de Banco de Dados

Este projeto agora suporta múltiplas configurações de banco de dados para facilitar o desenvolvimento entre diferentes ambientes (casa/trabalho).

## 📁 Arquivos de Configuração

- `config.py` - Configuração ativa (não editar diretamente)
- `config_casa.py` - Configuração da máquina de casa
- `config_trabalho.py` - Configuração da máquina do trabalho
- `config_example.py` - Exemplo de configuração

## 🔧 Como Configurar para o Trabalho

### 1. Edite as credenciais do trabalho:
Abra o arquivo `configuracao/config_trabalho.py` e altere:

```python
DB_CONFIG = {
    'driver': 'ODBC Driver 17 for SQL Server',  
    'server': 'SEU_SERVIDOR_TRABALHO',  # Ex: 'servidor.empresa.com' ou 'localhost\\SQLEXPRESS'
    'database': 'Dados_PRF',
    'uid': 'seu_usuario_trabalho',     # Ex: 'sa' ou seu usuário da empresa
    'pwd': 'sua_senha_trabalho',       # Sua senha do trabalho
    'port': 1433
}
```

### 2. Se usar autenticação Windows no trabalho:
Descomente e ajuste esta seção no `config_trabalho.py`:

```python
DB_CONFIG = {
    'driver': 'ODBC Driver 17 for SQL Server',
    'server': 'SEU_SERVIDOR_TRABALHO',
    'database': 'Dados_PRF',
    'trusted_connection': 'yes'
}
```

## 🚀 Como Trocar Entre Configurações

### Opção 1: Scripts .bat (Windows)
```cmd
# Para usar configuração de casa:
usar_config_casa.bat

# Para usar configuração do trabalho:
usar_config_trabalho.bat
```

### Opção 2: Script Python (recomendado)
```cmd
# Trocar para casa:
python trocar_config.py casa

# Trocar para trabalho:
python trocar_config.py trabalho

# Testar conexão atual:
python trocar_config.py test
```

### Opção 3: Manual
```cmd
# Para casa:
copy configuracao\config_casa.py configuracao\config.py

# Para trabalho:
copy configuracao\config_trabalho.py configuracao\config.py
```

## 🧪 Testando a Conexão

Após trocar a configuração, sempre teste:

```cmd
python trocar_config.py test
```

ou execute o dashboard para verificar se conecta corretamente.

## ⚠️ Importante

1. **Nunca edite `config.py` diretamente** - ele é sobrescrito pelos scripts
2. **Edite apenas `config_casa.py` e `config_trabalho.py`**
3. **Teste sempre após trocar** a configuração
4. **Mantenha as senhas seguras** - não commite credenciais reais no Git

## 🔍 Solução de Problemas

### Erro de conexão:
1. Verifique se o SQL Server está rodando
2. Confirme o nome do servidor/instância
3. Teste as credenciais manualmente
4. Verifique se a porta está aberta (firewall)

### Erro de driver:
Instale o driver ODBC:
```cmd
# Download do Microsoft ODBC Driver 17 for SQL Server
# https://docs.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server
```