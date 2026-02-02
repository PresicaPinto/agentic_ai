# Quick script to test both demos
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Testing Assignment 1 Demo" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

cd D:\agentic_ai\src\w5\assignment1_marketing_insights
Write-Host "Running: python demo_azure.py" -ForegroundColor Yellow
python demo_azure.py

Write-Host ""
Write-Host "============================================" -ForegroundColor Green
Write-Host "Testing Assignment 2 Demo" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""

cd D:\agentic_ai\src\w5\assignment2_feedback_triage
Write-Host "Running: python demo_azure.py" -ForegroundColor Yellow
python demo_azure.py

Write-Host ""
Write-Host "============================================" -ForegroundColor Magenta
Write-Host "Demos Complete!" -ForegroundColor Magenta
Write-Host "============================================" -ForegroundColor Magenta
