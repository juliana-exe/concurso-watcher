@echo off
REM Script para configurar e executar o Concurso Watcher

echo ========================================
echo   Concurso Watcher - Setup
echo ========================================
echo.

echo [1/3] Instalando dependencias...
pip install -r requirements_desktop.txt
if errorlevel 1 (
    echo ERRO: Falha ao instalar dependencias!
    pause
    exit /b 1
)
echo.

echo [2/3] Verificando instalacao...
python -c "import tkinter; import win10toast; print('OK - Todas as bibliotecas instaladas!')"
if errorlevel 1 (
    echo ERRO: Alguma biblioteca nao foi instalada corretamente!
    pause
    exit /b 1
)
echo.

echo [3/3] Iniciando aplicacao...
echo.
python concurso_watcher_app.py

pause
