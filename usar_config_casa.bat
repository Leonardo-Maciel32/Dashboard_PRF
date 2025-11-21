@echo off
REM Script para trocar para configuração da CASA
echo Alterando configuracao para CASA...
copy /Y "configuracao\config_casa.py" "configuracao\config.py"
echo Configuracao da CASA ativada!
echo Servidor: localhost\SQLLEONARDO
echo Database: Dados_PRF
pause