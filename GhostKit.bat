@echo off
setlocal
color 0A
title GhostKit: Portable Security Suite

cd /d "%~dp0"

:menu
cls
echo =======================================================
echo          GhostKit: Portable Security Suite
echo =======================================================
echo.
echo  1. Setup Environment (Creates folders ^& downloads dependencies)
echo  2. Run AI-Assisted Network Audit (Nmap)
echo  3. Run AI-Assisted Web Audit (Nuclei)
echo  4. Launch Wireshark
echo  5. Interactive AI Security Assistant
echo  6. Exit
echo.
set /p choice="Select an option (1-6): "

if "%choice%"=="1" powershell -ExecutionPolicy Bypass -File setup.ps1 & pause & goto menu
if "%choice%"=="2" goto run_audit
if "%choice%"=="3" goto run_web_audit
if "%choice%"=="4" goto run_wireshark
if "%choice%"=="5" goto run_ai
if "%choice%"=="6" exit

goto menu

:run_audit
echo.
echo Starting Network Audit...
if not exist tools\python\python.exe (
    echo [!] Portable Python not found. Using system Python...
    python scripts\network_audit.py
) else (
    tools\python\python.exe scripts\network_audit.py
)
pause
goto menu

:run_web_audit
echo.
echo Starting Web Audit...
if not exist tools\python\python.exe (
    echo [!] Portable Python not found. Using system Python...
    python scripts\web_audit.py
) else (
    tools\python\python.exe scripts\web_audit.py
)
pause
goto menu

:run_wireshark
echo.
echo Launching Wireshark...
if exist tools\wireshark\Wireshark.exe (
    start "" "tools\wireshark\Wireshark.exe"
) else (
    echo [!] Wireshark not found in tools\wireshark\
    echo Please run Option 1 or manually copy Wireshark Portable into the tools directory.
    pause
)
goto menu

:run_ai
echo.
echo Launching Interactive AI Assistant...
if not exist tools\python\python.exe (
    echo [!] Portable Python not found. Using system Python...
    python scripts\ai_assistant.py --interactive
) else (
    tools\python\python.exe scripts\ai_assistant.py --interactive
)
pause
goto menu
