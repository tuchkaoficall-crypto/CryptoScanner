@echo off
chcp 65001 >nul
echo.
echo  ╔══════════════════════════════════════════╗
echo  ║     CryptoScanner v2.0 — Сборка EXE     ║
echo  ╚══════════════════════════════════════════╝
echo.

:: Проверяем Python
python --version >nul 2>&1
if errorlevel 1 (
    echo  [ОШИБКА] Python не найден!
    echo.
    echo  Для Windows 7 скачайте Python 3.8.10:
    echo  32-bit: https://www.python.org/ftp/python/3.8.10/python-3.8.10.exe
    echo  64-bit: https://www.python.org/ftp/python/3.8.10/python-3.8.10-amd64.exe
    echo.
    pause
    exit /b 1
)

echo  [OK] Python найден
echo.

:: Устанавливаем зависимости
echo  Устанавливаем зависимости...
python -m pip install --upgrade pip -q
python -m pip install pyinstaller -q
echo  [OK] PyInstaller готов
echo.

:: Чистим старую сборку
if exist build   rmdir /s /q build
if exist dist    rmdir /s /q dist

:: Сборка — используем --onefile --console (НЕ --windowed, иначе окно не появится)
echo  Собираем EXE (1-2 минуты)...
pyinstaller --onefile --console --name CryptoScanner crypto_scanner_gui.py

echo.
if exist dist\CryptoScanner.exe (
    echo  ╔══════════════════════════════════════════╗
    echo  ║  ГОТОВО!  dist\CryptoScanner.exe         ║
    echo  ║  Запускайте от имени Администратора!     ║
    echo  ╚══════════════════════════════════════════╝
    :: Копируем рядом для удобства
    copy dist\CryptoScanner.exe CryptoScanner.exe >nul
    echo  Также скопирован как CryptoScanner.exe рядом с bat файлом
) else (
    echo  [ОШИБКА] Сборка не удалась. Проверьте вывод выше.
)

echo.
pause
