# AI News Daily Scraper - Quick Deploy Script

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  AI News Daily Scraper - Quick Deploy" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Check if Git is initialized
if (-not (Test-Path ".git")) {
    Write-Host "[1/5] Initializing Git repository..." -ForegroundColor Yellow
    git init
    Write-Host "  [OK] Git repository initialized" -ForegroundColor Green
} else {
    Write-Host "[1/5] Git repository already exists" -ForegroundColor Green
}

Write-Host ""
Write-Host "[2/5] Adding all files to Git..." -ForegroundColor Yellow
git add .
Write-Host "  [OK] Files added" -ForegroundColor Green

Write-Host ""
Write-Host "[3/5] Committing changes..." -ForegroundColor Yellow
git commit -m "Initial commit: AI News Daily Scraper

Features:
- Daily news scraping from ai.hubtoday.app
- Deep analysis with focus on Kaifeng City opportunities
- Generate HTML and Markdown reports
- Send WeChat notifications with online links
- Support multiple sharing platforms (GitHub Pages, Gist)

Tech Stack:
- Python 3.10+
- BeautifulSoup4 for web scraping
- Requests for HTTP handling
- Schedule for task automation
- python-dotenv for environment management
- GitHub Actions for CI/CD"
Write-Host "  [OK] Commit complete" -ForegroundColor Green

Write-Host ""
Write-Host "[4/5] Please enter GitHub repository URL:" -ForegroundColor Cyan
Write-Host "  Format: https://github.com/username/repository.git" -ForegroundColor Gray
Write-Host ""

$repoUrl = Read-Host

if ([string]::IsNullOrWhiteSpace($repoUrl)) {
    Write-Host "  [ERROR] Repository URL not entered" -ForegroundColor Red
    Write-Host ""
    Write-Host "Press any key to exit..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKeyAsNoEcho()
    exit 1
}

Write-Host ""
Write-Host "[5/5] Adding remote repository and pushing..." -ForegroundColor Yellow
git remote add origin $repoUrl
git branch -M main
git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "============================================================" -ForegroundColor Green
    Write-Host "  [SUCCESS] Deployment complete!" -ForegroundColor Green
    Write-Host "============================================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "1. Visit your GitHub repository:" -ForegroundColor White
    Write-Host "   https://github.com/your-username/ai-news-daily-scraper" -ForegroundColor Gray
    Write-Host ""
    Write-Host "2. Go to Settings -> Secrets and variables -> Actions" -ForegroundColor White
    Write-Host "3. Add the following secrets:" -ForegroundColor White
    Write-Host ""
    Write-Host "   Name: WECHAT_WEBHOOK_URL" -ForegroundColor Gray
    Write-Host "   Value: https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=625b2e79-eeeb-4a95-bf13-6c6611c33927" -ForegroundColor Gray
    Write-Host ""
    Write-Host "   Name: GITHUB_TOKEN" -ForegroundColor Gray
    Write-Host "   Value: your_github_personal_access_token_here" -ForegroundColor Gray
    Write-Host ""
    Write-Host "   Name: GITHUB_REPO_OWNER" -ForegroundColor Gray
    Write-Host "   Value: your_github_username" -ForegroundColor Gray
    Write-Host ""
    Write-Host "   Name: GITHUB_REPO_NAME" -ForegroundColor Gray
    Write-Host "   Value: ai-news-daily-scraper" -ForegroundColor Gray
    Write-Host ""
    Write-Host "4. Enable GitHub Pages:" -ForegroundColor White
    Write-Host "   Go to Settings -> Pages" -ForegroundColor Gray
    Write-Host "   Source: Deploy from a branch" -ForegroundColor Gray
    Write-Host "   Branch: gh-pages" -ForegroundColor Gray
    Write-Host "   Click Save" -ForegroundColor Gray
    Write-Host ""
    Write-Host "5. Create gh-pages branch:" -ForegroundColor White
    Write-Host "   In terminal run:" -ForegroundColor Gray
    Write-Host "   git checkout -b gh-pages" -ForegroundColor Gray
    Write-Host "   mkdir reports" -ForegroundColor Gray
    Write-Host "   echo '<!DOCTYPE html><html><head><meta charset=\"UTF-8\"><title>AI News Reports</title></head><body><h1>AI News Daily Reports</h1><p>Reports are stored in the /reports/ directory</p></body></html>' > index.html" -ForegroundColor Gray
    Write-Host "   git add ." -ForegroundColor Gray
    Write-Host "   git commit -m 'Add gh-pages structure'" -ForegroundColor Gray
    Write-Host "   git push -u origin gh-pages" -ForegroundColor Gray
    Write-Host ""
    Write-Host "6. Test manual run:" -ForegroundColor White
    Write-Host "   Go to Actions tab" -ForegroundColor Gray
    Write-Host "   Select AI News Daily Scraper workflow" -ForegroundColor Gray
    Write-Host "   Click Run workflow button" -ForegroundColor Gray
    Write-Host "   Select branch: main" -ForegroundColor Gray
    Write-Host "   Click green Run workflow button" -ForegroundColor Gray
    Write-Host ""
    Write-Host "7. View online reports:" -ForegroundColor White
    Write-Host "   Visit: https://your-username.github.io/ai-news-daily-scraper/" -ForegroundColor Gray
    Write-Host ""
    Write-Host "For detailed instructions, see:" -ForegroundColor Cyan
    Write-Host "   GITHUB_UPLOAD_GUIDE.md" -ForegroundColor White
    Write-Host "   ONLINE_SHARING_GUIDE.md" -ForegroundColor White
    Write-Host ""
    Write-Host "============================================================" -ForegroundColor Green
    Write-Host "  Deployment successful!" -ForegroundColor Green
    Write-Host "============================================================" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "============================================================" -ForegroundColor Red
    Write-Host "  [ERROR] Push failed" -ForegroundColor Red
    Write-Host "============================================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please check:" -ForegroundColor Yellow
    Write-Host "  1. Repository URL is correct" -ForegroundColor Gray
    Write-Host "  2. Network connection is normal" -ForegroundColor Gray
    Write-Host "  3. GitHub account is logged in" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Press any key to exit..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKeyAsNoEcho()
    exit 1
}
