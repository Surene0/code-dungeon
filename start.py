#!/usr/bin/env python3
"""
Универсальный скрипт запуска
"""

import os
import sys
import subprocess

def main():
    print("=" * 50)
    print("CODE DUNGEON - Обучающая игра по программированию")
    print("=" * 50)
    print()
    print("Всего уровней: 21")
    print("Научитесь решать задачи от простых к сложным")
    print()
    
    # Проверяем наличие pygame
    try:
        import pygame
        print("✓ PyGame установлен")
    except ImportError:
        print("✗ PyGame не установлен")
        print("Устанавливаем...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame"])
            print("✓ PyGame установлен")
        except:
            print("✗ Не удалось установить PyGame")
            print("Установите вручную: pip install pygame")
            input("Нажмите Enter для выхода...")
            return
    
    # Запускаем игру
    print("\nЗапуск игры...")
    if os.path.exists("main.py"):
        os.execl(sys.executable, sys.executable, "main.py")
    else:
        print("Ошибка: файл main.py не найден!")
        input("Нажмите Enter для выхода...")

if __name__ == "__main__":
    main()