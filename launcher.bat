@echo off
call "%~dp0\projectvenv\Scripts\activate.bat"
python "%~dp0\src\tray_app.py"
