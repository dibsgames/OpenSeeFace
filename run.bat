@echo off
cd /d "%~dp0" || exit /b 1
choice /m "Allow camera 0 and send one face to 127.0.0.1:11573 for this session"
if errorlevel 2 exit /b 1
if not "%errorlevel%"=="1" exit /b 1
".venv\Scripts\python.exe" facetracker.py --allow-camera -c 0
