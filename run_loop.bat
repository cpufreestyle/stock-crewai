@echo off
chcp 65001 >nul
rem 就地运行: %~dp0 = 本脚本所在目录, 不写死别人的工作区路径
cd /d "%~dp0"

rem 优先用仓库自带 venv, 其次 py 启动器, 最后退回 PATH 里的 python
if exist "%~dp0.venv\Scripts\python.exe" (
    set "PY=%~dp0.venv\Scripts\python.exe"
) else (
    where py >nul 2>nul && (set "PY=py -3.12") || (set "PY=python")
)

echo [run_loop] using %PY%
%PY% run_virtual_v4.py --loop
