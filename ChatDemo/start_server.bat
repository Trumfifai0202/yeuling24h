@echo off
title Chat Demo - Local Server
cd /d "%~dp0"
echo Starting local chat demo server...
echo.
echo Find your PC IPv4 address with: ipconfig
echo Then open on your phone: http://YOUR-PC-IP:8000
echo.
py -m http.server 8000 --bind 0.0.0.0
pause
