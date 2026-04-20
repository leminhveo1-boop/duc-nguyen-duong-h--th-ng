@echo off
chcp 65001 >nul
REM === KÉO THẢ FILE GHI ÂM VÀO ĐÂY ĐỂ TỰ ĐỘNG CHUYỂN THÀNH CHỮ ===
REM Shortcut tới tools\transcribe.bat

set "SCRIPT_DIR=%~dp0"
call "%SCRIPT_DIR%tools\transcribe.bat" "%~1"
