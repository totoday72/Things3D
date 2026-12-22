@echo off
setlocal
title Things3D
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" goto sin_instalar

".venv\Scripts\python.exe" app.py
if errorlevel 1 pause
exit /b

:sin_instalar
echo.
echo  Primero abre instalar.bat para instalar las dependencias.
echo.
pause
exit /b 1
