@echo off
REM Change directory to the folder containing this batch file
cd /d %~dp0

REM Optional: clean previous build
if exist build rd /s /q build

REM Compile with Nuitka
venv\Scripts\python -m nuitka --onefile ^
    --python-flag=no_docstrings ^
    --output-filename=PlanetCoaster2FileManager.exe ^
    --windows-icon-from-ico=icon.ico ^
    --windows-console-mode=hide ^
    --nofollow-import-to=doctest ^
    --include-data-dir=static=static ^
    --include-data-dir=templates=templates ^
    --output-dir=build ^
    main.py

echo Compilation finished!
pause