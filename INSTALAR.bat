@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
echo ============================================================
echo   Clinical Assistant - Instalacion (solo se hace una vez)
echo ============================================================
where py >nul 2>nul
if %errorlevel%==0 (set "PY=py -3") else (set "PY=python")
%PY% --version >nul 2>nul
if errorlevel 1 (
  echo [ERROR] No se encontro Python. Instale Python 3.11, 3.12 o 3.13 desde https://www.python.org/downloads/
  echo         y marque la casilla "Add python.exe to PATH". Luego vuelva a ejecutar este archivo.
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  echo Creando entorno virtual .venv ...
  %PY% -m venv .venv || (echo [ERROR] No se pudo crear el entorno virtual. & pause & exit /b 1)
)
call ".venv\Scripts\activate.bat"
echo Instalando dependencias (puede tardar unos minutos) ...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt || (echo [ERROR] Fallo la instalacion de dependencias. & pause & exit /b 1)
echo Creando la base de demostracion con pacientes FICTICIOS ...
python crear_demo.py
echo.
echo Instalacion terminada. Para abrir la aplicacion haga doble clic en INICIAR.bat
echo (Opcional) IA local: instale Ollama desde https://ollama.com y ejecute:  ollama pull llama3.1:8b
pause
