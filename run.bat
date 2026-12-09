@echo off
setlocal
cd /d "%~dp0"

py -3 -m src.main examples\network_config.uc -o build\network_config.json
set "EXIT_CODE=%ERRORLEVEL%"

if "%EXIT_CODE%"=="0" (
    echo.
    echo Conversion completed successfully.
) else (
    echo.
    echo Conversion failed with code %EXIT_CODE%.
)

echo.
pause
exit /b %EXIT_CODE%
