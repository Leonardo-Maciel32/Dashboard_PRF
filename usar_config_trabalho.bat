@echo off
REM Script para trocar para configuração do TRABALHO
echo Alterando configuracao para TRABALHO...
copy /Y "configuracao\config_trabalho.py" "configuracao\config.py"
echo Configuracao do TRABALHO ativada!
echo ATENCAO: Edite config_trabalho.py com as credenciais corretas do trabalho
echo Servidor: SERVIDOR_TRABALHO (editar)
echo Database: Dados_PRF
pause