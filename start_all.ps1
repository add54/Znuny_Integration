
Write-Host "Starting Luxembourg Job Agent System..."

# Define paths
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$VenvPython = Join-Path $ScriptDir "venv\Scripts\python.exe"

if (-not (Test-Path $VenvPython)) {
    Write-Error "Virtual environment not found at $VenvPython. Please run 'python -m venv venv' and install requirements."
    exit 1
}

Write-Host "1. Starting Python AI Agent Service (Mocked)..."
$pythonProcess = Start-Process -FilePath $VenvPython -ArgumentList "run_service_mocked.py" -PassThru -NoNewWindow

Start-Sleep -Seconds 5

Write-Host "2. Starting Node-RED Workflow..."
# Use npx -y to avoid 'Need to install the following packages' prompt blocking execution
$nodeRedProcess = Start-Process npx -ArgumentList "-y node-red -u . -p 1880 --userDir ." -PassThru -NoNewWindow
# Note: npx might fail if not in PATH, but assuming node/npm are installed as verified earlier.

Write-Host "System running!"
Write-Host "Python API: http://localhost:8000/docs"
Write-Host "Node-RED: http://localhost:1880"
Write-Host "Node-RED Dashboard: http://localhost:1880/ui"

Read-Host -Prompt "Press Enter to stop all services..."

Stop-Process -Id $pythonProcess.Id
if ($nodeRedProcess) {
    Stop-Process -Id $nodeRedProcess.Id
}
Write-Host "Services stopped."
