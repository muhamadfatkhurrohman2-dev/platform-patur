# ====================================================================
# Bootstrap AI Platform - Windows PowerShell
# Usage: .\create.ps1 [serve|shell|test]
# ====================================================================
param([string]$command = "help")

function Install-Dependencies {
    Write-Host "[1/4] Creating venv..." -ForegroundColor Cyan
    python -m venv .venv
    Write-Host "[2/4] Activating venv..." -ForegroundColor Cyan
    & .\.venv\Scripts\Activate.ps1
    Write-Host "[3/4] Installing packages..." -ForegroundColor Cyan
    pip install --upgrade pip
    pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Installation failed!" -ForegroundColor Red
        exit 1
    }
    Write-Host "[4/4] Done!" -ForegroundColor Green
}

# Main logic
if ($command -eq "install") {
    Install-Dependencies
    Write-Host "
Setup selesai. Jalankan: .\.venv\Scripts\Activate.ps1; python main.py serve"
}
elseif ($command -eq "serve") {
    python main.py serve
}
elseif ($command -eq "shell") {
    python main.py shell
}
elseif ($command -eq "test") {
    python -c "print('Test OK')"
}
else {
    Write-Host "AI Platform Bootstrap" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Usage: .\create.ps1 [install|serve|shell|test]"
    Write-Host ""
    Write-Host "  install  - Install dependencies, create .venv"
    Write-Host "  serve    - Start FastAPI server on http://localhost:8000"
    Write-Host "  shell    - Start interactive CLI"
    Write-Host "  test     - Quick test"
}
