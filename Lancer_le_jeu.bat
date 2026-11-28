@echo off
rem Lance THE CASH en plein ecran dans Windows Terminal (sinon console agrandie)
set DIR=%~dp0
where wt >nul 2>nul
if %errorlevel%==0 (
  start "" wt -F --title "THE CASH" -d "%DIR%." "%DIR%jouer.bat"
) else (
  start "" /max cmd /c "%DIR%jouer.bat"
)
