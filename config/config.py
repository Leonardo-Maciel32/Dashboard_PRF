# Configuração do Banco de Dados - MÁQUINA DE CASA
# IMPORTANTE: Esta é a configuração da sua máquina pessoal

DB_CONFIG = {
    'driver': 'ODBC Driver 17 for SQL Server',  
    'server': 'localhost\\SQLPRS', 
    'database': 'Dados_PRF',
    'uid': 'sa',  
    'pwd': 'abc123@'  
}

# Para usar autenticação Windows (sem usuário/senha):
# Descomente as linhas abaixo e comente o DB_CONFIG acima
"""
DB_CONFIG = {
    'driver': 'ODBC Driver 17 for SQL Server',
    'server': 'localhost\\SQLEXPRESS',  # Ajuste conforme sua instalação
    'database': 'Dados_PRF',
    'trusted_connection': 'yes'
}
"""
"""
DB_CONFIG = {
    'driver': 'ODBC Driver 17 for SQL Server',  
    'server': 'localhost\\SQLPRS',  # Servidor da máquina de casa
    'database': 'Dados_PRF',
    'uid': 'sa',  
    'pwd': 'abc123@'  # Senha da máquina de casa
}
"""

"""
DB_CONFIG = {
    'driver': 'ODBC Driver 17 for SQL Server',  
    'server': 'localhost\\SQLLEONARDO',  # Servidor da máquina de casa
    'database': 'Dados_PRF',
    'uid': 'sa',  
    'pwd': '32361214'  # Senha da máquina de casa
}
"""