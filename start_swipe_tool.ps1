Write-Host "Starting Dermatologist Swipe Tool..." -ForegroundColor Green
Write-Host ""

# Start the Flask API in the background
Start-Process -FilePath "python" -ArgumentList "relabel_api.py" -WindowStyle Hidden

# Wait a moment for the API to start
Start-Sleep -Seconds 2

# Open the swipe tool in the default browser
Start-Process "http://localhost:8080/dermatologist_swipe_tool.html"

Write-Host ""
Write-Host "Dermatologist Swipe Tool launched!" -ForegroundColor Green
Write-Host "- API running on http://localhost:5000" -ForegroundColor Cyan
Write-Host "- Interface running on http://localhost:8080/dermatologist_swipe_tool.html" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press any key to stop the API server..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

# Kill the Python process
Get-Process python -ErrorAction SilentlyContinue | Stop-Process -Force
Write-Host "API server stopped." -ForegroundColor Red
