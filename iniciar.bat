@echo off
title Monitor de Investimentos - Iniciando...
echo ==========================================
echo 🚀 MONITOR DE INVESTIMENTOS - INICIANTES
echo ==========================================
echo.
echo 📋 Verificando se tudo esta pronto...
echo.

cd backend

echo 🐍 Verificando se Python esta instalado...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ❌ ERRO: Python nao foi encontrado!
    echo.
    echo 💡 SOLUCAO:
    echo 1. Va em https://python.org
    echo 2. Baixe e instale Python 3.8+
    echo 3. IMPORTANTE: Marque "Add Python to PATH"
    echo 4. Tente novamente
    echo.
    pause
    exit /b 1
)

echo ✅ Python encontrado!
echo.

echo 📦 Verificando dependencias...
python -c "import flask" >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  Flask nao encontrado. Instalando...
    pip install flask python-dotenv
    if %errorlevel% neq 0 (
        echo.
        echo ❌ ERRO: Nao foi possivel instalar dependencias
        echo 💡 Tente executar manualmente: pip install flask
        echo.
        pause
        exit /b 1
    )
) else (
    echo ✅ Dependencias OK!
)

echo.
echo 📁 Preparando pasta de dados...
if not exist "data" (
    mkdir data
    echo ✅ Pasta 'data' criada!
) else (
    echo ✅ Pasta 'data' ja existe!
)

echo.
echo ==========================================
echo 🌐 INICIANDO SERVIDOR WEB...
echo ==========================================
echo.
echo 💻 Backend rodando em: http://127.0.0.1:5000
echo 🎨 Frontend: Abra frontend/index.html no navegador
echo.
echo 💡 DICAS:
echo - Deixe esta janela ABERTA enquanto usa o app
echo - Para parar: pressione Ctrl + C
echo - O navegador pode abrir automaticamente
echo.
echo ==========================================

REM Tentar abrir o frontend automaticamente
timeout /t 2 >nul
start "" "..\frontend\index.html"

echo 🚀 Iniciando servidor Python...
echo.
python simple_app.py

echo.
echo ==========================================
echo 👋 Servidor foi parado. Até logo!
echo ==========================================
pause