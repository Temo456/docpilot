@echo off
chcp 65001 >nul
echo ========================================
echo   DocPilot 发布到 GitHub
echo ========================================
echo.

:: 检查是否已登录 GitHub CLI
echo [1/5] 检查 GitHub 登录状态...
gh auth status >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ❌ 未检测到 GitHub 登录
    echo.
    echo 请先运行以下命令登录 GitHub:
    echo   gh auth login
    echo.
    echo 或者手动在浏览器中创建仓库：
    echo   https://github.com/new
    echo.
    pause
    exit /b 1
)
echo ✅ GitHub 已登录

echo.
echo [2/5] 检查是否已关联远程仓库...
git remote -v | findstr origin >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo 请输入你的 GitHub 用户名:
    set /p GITHUB_USER=用户名：
    if not defined GITHUB_USER (
        echo ❌ 用户名不能为空
        pause
        exit /b 1
    )
    
    echo.
    echo 正在关联远程仓库...
    git remote add origin https://github.com/%GITHUB_USER%/docpilot.git
    if %errorlevel% neq 0 (
        echo ❌ 关联失败，可能已存在远程仓库
        pause
        exit /b 1
    )
    echo ✅ 远程仓库已关联：https://github.com/%GITHUB_USER%/docpilot.git
) else (
    echo ✅ 已关联远程仓库
)

echo.
echo [3/5] 切换主分支到 main...
git branch -M main >nul 2>&1
echo ✅ 分支已切换

echo.
echo [4/5] 推送到 GitHub...
echo ⏳ 正在推送，请稍候...
git push -u origin main
if %errorlevel% neq 0 (
    echo.
    echo ❌ 推送失败
    echo.
    echo 可能原因:
    echo 1. 仓库不存在，请先在 GitHub 创建空仓库
    echo 2. 网络问题，请检查网络连接
    echo.
    pause
    exit /b 1
)
echo ✅ 推送成功！

echo.
echo [5/5] 获取仓库信息...
gh repo view --json url,nameWithOwner 2>nul | findstr "url" >nul 2>&1
if %errorlevel% equ 0 (
    for /f "tokens=2*" %%a in ('gh repo view --json url ^| findstr "url"') do (
        set REPO_URL=%%b
    )
    echo.
    echo ========================================
    echo   🎉 发布成功！
    echo ========================================
    echo.
    echo 📦 仓库地址：%REPO_URL%
    echo.
    echo 下一步:
    echo 1. 访问仓库页面
    echo 2. 添加 GitHub Actions (可选)
    echo 3. 创建第一个 Release
    echo 4. 写推广文章
    echo.
    echo 推广文案已保存在 PUBLISH_GUIDE.md
    echo.
) else (
    echo.
    echo ========================================
    echo   🎉 推送成功！
    echo ========================================
    echo.
)

pause
