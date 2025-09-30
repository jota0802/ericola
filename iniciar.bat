@echo off
echo ========================================
echo   MONITOR DE INVESTIMENTOS
echo   Inicializando aplicacao...
echo ========================================
echo.

cd backend

echo Verificando Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: Python nao encontrado!
    echo Instale Python 3.8+ de https://python.org
    pause
    exit /b 1
)

echo Instalando dependencias...
pip install flask python-dotenv

echo.
echo Criando diretorio de dados...
if not exist "data" mkdir data

echo.
echo ========================================
echo   INICIANDO SERVIDOR...
echo ========================================
echo.
echo Frontend: Abrir frontend/index.html no navegador
echo Backend API: http://127.0.0.1:5000
echo.

python simple_app.py