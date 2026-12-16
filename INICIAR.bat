@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Primero ejecute INSTALAR.bat
  pause
  exit /b 1
)
call ".venv\Scripts\activate.bat"
REM --- Seguridad: Ollama sin modelos en la nube; nada de telemetria; solo localhost ---
set OLLAMA_NO_CLOUD=1
set OLLAMA_HOST=127.0.0.1:11434
set STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
set NO_PROXY=localhost,127.0.0.1
echo Abriendo Clinical Assistant en http://localhost:8501  (no cierre esta ventana mientras la usa)
python -m streamlit run app.py --server.address localhost --server.port 8501 --browser.gatherUsageStats false
pause
