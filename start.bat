@echo off
chcp 65001 > nul
echo ========================================
echo        CODE DUNGEON - Запуск
echo ========================================
echo.

REM Проверяем Python
python --version > nul 2>&1
if errorlevel 1 (
    echo ОШИБКА: Python не найден!
    echo Установите Python с python.org
    pause
    exit /b 1
)

echo Проверяем PyGame...
python -c "import pygame" 2>nul
if errorlevel 1 (
    echo PyGame не установлен. Устанавливаем...
    pip install pygame
    echo.
)

echo Запускаем игру...
echo.
python main.py

pause