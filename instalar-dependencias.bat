@echo off
echo ========================================
echo 🎯 INSTALADOR AUTOMATICO - INICIANTES
echo ========================================
echo.
echo Este script vai instalar tudo que voce precisa!
echo Certifique-se de que o Python ja esta instalado.
echo.
pause

echo 📦 Instalando dependencias...
cd backend
pip install -r simple_requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo ❌ ERRO: Nao foi possivel instalar as dependencias
    echo 💡 Verifique se o Python esta instalado corretamente
    echo 💡 Tente executar: pip install flask
    echo.
    pause
    exit /b 1
)

echo.
echo ✅ Dependencias instaladas com sucesso!
echo.
echo 🚀 Agora voce pode usar o iniciar.bat para rodar o projeto
echo.
pause