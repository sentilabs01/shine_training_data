@echo off
echo Starting Dermatologist Swipe Tool...
echo.

REM Start the Flask API in the background
start /B python relabel_api.py

REM Wait a moment for the API to start
timeout /t 2 /nobreak >nul

REM Start the web server in the background
start /B python -m http.server 8000

REM Wait a moment for the web server to start
timeout /t 2 /nobreak >nul

REM Open the swipe tool in the default browser
start http://localhost:8000/dermatologist_swipe_tool.html

echo.
echo Dermatologist Swipe Tool launched!
echo - API running on http://localhost:5000
echo - Interface running on http://localhost:8000/dermatologist_swipe_tool.html
echo.
echo Press any key to stop the API server...
pause >nul

REM Kill the Python process
taskkill /f /im python.exe >nul 2>&1
echo API server stopped.
