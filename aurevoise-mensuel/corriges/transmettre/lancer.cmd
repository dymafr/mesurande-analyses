@echo off
rem Lance le rapport sans personne devant l'ecran : lancer.cmd dernier
cd /d "%~dp0"
set "PATH=%USERPROFILE%\.local\bin;%PATH%"
echo === %date% %time% ===>> journal.txt
uv run rapport.py %1 >> journal.txt 2>&1
