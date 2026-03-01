@echo off
chcp 65001 >nul
echo ========================================
echo   AI资讯日报 - 快速部署脚本
echo ========================================
echo.

REM 检查是否已初始化Git
if not exist ".git" (
    echo [1/5] 初始化Git仓库...
    git init
    echo ✓ Git仓库初始化完成
) else (
    echo [1/5] Git仓库已存在
)

echo.
echo [2/5] 添加所有文件到Git...
git add .
echo ✓ 文件已添加

echo.
echo [3/5] 提交更改...
git commit -m "Initial commit: AI News Daily Scraper"
echo ✓ 提交完成

echo.
echo [4/5] 请输入GitHub仓库地址：
echo 格式: https://github.com/用户名/仓库名.git
set /p repo_url="仓库地址: "

if "%repo_url%"=="" (
    echo ❌ 未输入仓库地址，部署终止
    pause
    exit /b 1
)

echo.
echo [5/5] 添加远程仓库并推送...
git remote add origin %repo_url% 2>nul
git branch -M main
git push -u origin main

echo.
echo ========================================
echo   ✓ 部署完成！
echo ========================================
echo.
echo 接下来的步骤：
echo 1. 访问你的GitHub仓库
echo 2. 进入 Settings -> Secrets and variables -> Actions
echo 3. 添加名为 WECHAT_WEBHOOK_URL 的Secret
echo 4. 值为: https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=625b2e79-eeeb-4a95-bf13-6c6611c33927
echo 5. 进入 Actions 页面手动测试运行
echo.
echo 详细说明请查看 DEPLOYMENT.md
echo.
pause
