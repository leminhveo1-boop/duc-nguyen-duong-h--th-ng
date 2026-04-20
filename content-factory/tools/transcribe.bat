@echo off
chcp 65001 >nul
set "SCRIPT_DIR=%~dp0"
set "PROJECT_DIR=%SCRIPT_DIR%.."
set "VENV_PYTHON=%PROJECT_DIR%\.system\venv_whisper\Scripts\python.exe"
set "TRANSCRIBE_SCRIPT=%SCRIPT_DIR%transcribe.py"

if not exist "%VENV_PYTHON%" (
    echo Lỗi: Không tìm thấy Python ở vị trí: %VENV_PYTHON%
    pause
    exit /b 1
)

if "%~1"=="" (
    echo Lỗi: Bạn chưa đưa file âm thanh vào!
    echo Vui lòng KÉO THẢ file âm thanh .mp3 vào biểu tượng file transcribe.bat này.
    pause
    exit /b 1
)

echo =========================================================
echo DANG KHOI DONG AI WHISPER DE PHIEN AM FILE:
echo =^> %~1
echo Vui long doi, qua trinh nay co the mat vai phut...
echo (Lần đầu tiên chạy ứng dụng sẽ tải về mô hình AI ~400MB)
echo =========================================================

"%VENV_PYTHON%" "%TRANSCRIBE_SCRIPT%" "%~1"
pause
