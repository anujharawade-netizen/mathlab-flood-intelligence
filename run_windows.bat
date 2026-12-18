@echo off
setlocal
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (echo Python 3.10+ was not found. Install Python and enable Add Python to PATH.& pause & exit /b 1)
if not exist ".venv\Scripts\python.exe" python -m venv .venv
call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (echo Installation failed. See README.md.& pause & exit /b 1)
python app.py
endlocal
