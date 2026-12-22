@echo off
setlocal
title Instalar - Things3D
cd /d "%~dp0"

if not exist "app.py" goto sin_archivos

set "PY="
py -3 -c "import sys; sys.exit(sys.version_info < (3,9))" >nul 2>nul
if not errorlevel 1 set "PY=py -3"
if defined PY goto crear
python -c "import sys; sys.exit(sys.version_info < (3,9))" >nul 2>nul
if not errorlevel 1 set "PY=python"
if defined PY goto crear
goto sin_python

:crear
echo.
echo  [1/2] Preparando el entorno de Python...
%PY% -m venv --clear .venv
if errorlevel 1 goto error

echo  [2/2] Instalando dependencias (necesita internet)...
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -r requirements.txt
if errorlevel 1 goto error

echo.
echo  Instalacion terminada. Ahora abre ejecutar.bat
echo.
pause
exit /b 0

:sin_python
echo.
echo  No se encontro Python 3.9 o superior.
echo  Descargalo de https://www.python.org/downloads/
echo  Al instalarlo marca la casilla "Add python.exe to PATH"
echo  y despues vuelve a abrir instalar.bat
echo.
pause
exit /b 1

:sin_archivos
echo.
echo  Faltan archivos del programa. Extrae el .zip completo
echo  en una carpeta y abre instalar.bat desde ahi.
echo.
pause
exit /b 1

:error
echo.
echo  La instalacion fallo. Revisa el mensaje de arriba.
echo.
pause
exit /b 1
