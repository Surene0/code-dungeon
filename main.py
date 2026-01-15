"""
Главный файл игры - работает без лаунчера
"""

import pygame
import sys

# Импорты из папки game
try:
    from game.challenges import get_challenge_by_id, get_total_challenges
    from game.editor import CodeEditor
    from game.ui import Button, Panel, Label
    from game.player import Player
except ImportError:
    # Если запускаем напрямую
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from challenges import get_challenge_by_id, get_total_challenges
    from editor import CodeEditor
    from ui import Button, Panel, Label
    from player import Player

# Инициализация PyGame
pygame.init()

# Настройки
WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Code Dungeon")
clock = pygame.time.Clock()

# Цветовая палитра
BACKGROUND = (10, 15, 25)
PANEL_COLOR = (20, 25, 35)
PANEL_BORDER = (40, 50, 70)
TEXT_COLOR = (230, 230, 230)
TEXT_SECONDARY = (180, 180, 180)
BUTTON_COLOR = (50, 100, 150)
BUTTON_HOVER = (70, 120, 180)
SUCCESS_COLOR = (80, 180, 80)
ERROR_COLOR = (200, 80, 80)
WARNING_COLOR = (220, 170, 60)
ACCENT_COLOR = (100, 150, 220)
INPUT_COLOR = (30, 35, 50)

# Шрифты
try:
    font_large = pygame.font.Font(None, 42)
    font_medium = pygame.font.Font(None, 28)
    font_small = pygame.font.Font(None, 22)
    font_mono = pygame.font.SysFont("Consolas", 20)
except:
    font_large = pygame.font.SysFont("Arial", 42, bold=True)
    font_medium = pygame.font.SysFont("Arial", 28)
    font_small = pygame.font.SysFont("Arial", 22)
    font_mono = pygame.font.SysFont("Courier", 20)

class NameInput:
    def __init__(self):
        self.name = ""
        self.active = True
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and self.name.strip():
                    return False, self.name
                elif event.key == pygame.K_BACKSPACE:
                    self.name = self.name[:-1]
                elif event.key == pygame.K_ESCAPE:
                    return False, "Игрок"
                else:
                    if event.unicode and event.unicode.isprintable() and len(self.name) < 20:
                        self.name += event.unicode
        
        return True, None
    
    def draw(self):
        screen.fill(BACKGROUND)
        
        # Заголовок
        title = font_large.render("CODE DUNGEON", True, ACCENT_COLOR)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 150))
        
        # Подзаголовок
        subtitle = font_medium.render("Введите ваше имя:", True, TEXT_SECONDARY)
        screen.blit(subtitle, (WIDTH//2 - subtitle.get_width()//2, 250))
        
        # Поле ввода
        input_rect = pygame.Rect(WIDTH//2 - 200, 300, 400, 60)
        pygame.draw.rect(screen, INPUT_COLOR, input_rect, border_radius=12)
        pygame.draw.rect(screen, PANEL_BORDER, input_rect, 3, border_radius=12)
        
        # Текст
        name_text = font_medium.render(self.name + "|", True, TEXT_COLOR)
        screen.blit(name_text, (input_rect.x + 20, input_rect.y + 15))
        
        # Инструкция
        instruction = font_small.render("Нажмите Enter чтобы начать", True, TEXT_SECONDARY)
        screen.blit(instruction, (WIDTH//2 - instruction.get_width()//2, 400))
        
        # Подсказка
        hint = font_small.render("Или Escape для имени по умолчанию", True, (120, 120, 120))
        screen.blit(hint, (WIDTH//2 - hint.get_width()//2, 440))
        
        pygame.display.flip()

class Game:
    def __init__(self, player_name="Игрок"):
        self.player = Player(player_name)
        self.code_editor = CodeEditor(400, 120, 770, 450)
        self.current_challenge_id = 1
        self.current_challenge = get_challenge_by_id(self.current_challenge_id)
        
        if self.current_challenge:
            self.code_editor.set_code(self.current_challenge.template)
        
        self.test_results = []
        self.showing_hints = False
        
        self._create_ui()
    
    def _create_ui(self):
        # Панели
        panel_width = 350
        self.info_panel = Panel(25, 25, panel_width, 120)
        self.task_panel = Panel(25, 160, panel_width, 510)
        self.results_panel = Panel(25, 685, panel_width, 90)
        
        # Кнопки - простая компоновка
        button_y = 590
        button_width = 180
        button_height = 50
        
        # Первый ряд (4 кнопки)
        self.run_button = Button(400, button_y, button_width, button_height, 
                                "ЗАПУСТИТЬ", font_medium, 
                                color=(60, 180, 75), hover_color=(80, 200, 95))
        
        self.prev_button = Button(590, button_y, button_width, button_height, 
                                 "НАЗАД", font_medium,
                                 color=(100, 100, 120), hover_color=(120, 120, 140))
        
        self.next_button = Button(780, button_y, button_width, button_height,
                                 "ДАЛЬШЕ", font_medium)
        
        self.reset_button = Button(970, button_y, button_width, button_height,
                                  "СБРОС", font_medium,
                                  color=(180, 130, 70), hover_color=(200, 150, 90))
        
        # Вторая строка кнопок (подсказки и выход)
        button_y2 = button_y + button_height + 10
        self.hints_button = Button(400, button_y2, button_width, button_height,
                                  "ПОДСКАЗКИ", font_medium,
                                  color=WARNING_COLOR, hover_color=(240, 190, 80))
        
        self.menu_button = Button(590, button_y2, button_width, button_height,
                                 "МЕНЮ (ESC)", font_medium,
                                 color=(150, 100, 180), hover_color=(170, 120, 200))
        
        self.exit_button = Button(780, button_y2, button_width, button_height,
                                 "ВЫХОД", font_medium,
                                 color=(200, 80, 80), hover_color=(220, 100, 100))
        
        # Метки
        self.player_label = Label(45, 45, f"Игрок: {self.player.name}", font_medium)
        self.level_label = Label(45, 85, f"Уровень: {self.player.level} | Опыт: {self.player.xp}", font_small)
        self.task_label = Label(45, 180, "ЗАДАНИЕ:", font_medium)
        self.challenge_label = Label(45, 220, "", font_medium, ACCENT_COLOR)
        self.results_label = Label(45, 700, "РЕЗУЛЬТАТЫ:", font_medium)
        
        self.update_ui()
    
    def update_ui(self):
        self.player_label.set_text(f"Игрок: {self.player.name}")
        self.level_label.set_text(f"Уровень: {self.player.level} | Опыт: {self.player.xp}")
        
        if self.current_challenge:
            self.challenge_label.set_text(f"Уровень {self.current_challenge.id}: {self.current_challenge.name}")
    
    def handle_events(self):
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            elif event.type == pygame.KEYDOWN:
                self.code_editor.handle_event(event)
                
                if event.key == pygame.K_F5:
                    self.run_tests()
                elif event.key == pygame.K_F1:
                    self.reset_code()
                elif event.key == pygame.K_TAB and pygame.key.get_mods() & pygame.KMOD_CTRL:
                    self.next_challenge()
                elif event.key == pygame.K_ESCAPE:
                    self.showing_hints = False
                    # Показать простое меню выхода
                    if self.show_simple_menu():
                        return False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.code_editor.handle_mouse_click(event.pos)
                    
                    # Проверяем кнопки
                    if self.run_button.rect.collidepoint(mouse_pos):
                        self.run_tests()
                    elif self.prev_button.rect.collidepoint(mouse_pos):
                        self.prev_challenge()
                    elif self.next_button.rect.collidepoint(mouse_pos):
                        self.next_challenge()
                    elif self.reset_button.rect.collidepoint(mouse_pos):
                        self.reset_code()
                    elif self.hints_button.rect.collidepoint(mouse_pos):
                        self.showing_hints = not self.showing_hints
                    elif self.menu_button.rect.collidepoint(mouse_pos):
                        if self.show_simple_menu():
                            return False
                    elif self.exit_button.rect.collidepoint(mouse_pos):
                        return False
        
        # Обновляем hover состояние кнопок
        self.run_button.update(mouse_pos, False)
        self.prev_button.update(mouse_pos, False)
        self.next_button.update(mouse_pos, False)
        self.reset_button.update(mouse_pos, False)
        self.hints_button.update(mouse_pos, False)
        self.menu_button.update(mouse_pos, False)
        self.exit_button.update(mouse_pos, False)
        
        return True
    
    def show_simple_menu(self):
        """Простое меню подтверждения выхода"""
        menu_running = True
        choice = None
        
        while menu_running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return True
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return False
                    elif event.key == pygame.K_y:
                        return True
                    elif event.key == pygame.K_n:
                        return False
            
            # Рисуем меню поверх
            menu_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            menu_surface.fill((0, 0, 0, 180))
            screen.blit(menu_surface, (0, 0))
            
            # Панель меню
            menu_rect = pygame.Rect(WIDTH//2 - 200, HEIGHT//2 - 100, 400, 200)
            pygame.draw.rect(screen, PANEL_COLOR, menu_rect, border_radius=15)
            pygame.draw.rect(screen, PANEL_BORDER, menu_rect, 3, border_radius=15)
            
            # Текст
            title = font_medium.render("ВЫХОД ИЗ ИГРЫ", True, ACCENT_COLOR)
            screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//2 - 70))
            
            question = font_small.render("Вы действительно хотите выйти?", True, TEXT_COLOR)
            screen.blit(question, (WIDTH//2 - question.get_width()//2, HEIGHT//2 - 30))
            
            # Кнопки
            yes_rect = pygame.Rect(WIDTH//2 - 150, HEIGHT//2 + 20, 140, 50)
            no_rect = pygame.Rect(WIDTH//2 + 10, HEIGHT//2 + 20, 140, 50)
            
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()[0]
            
            # Кнопка Да
            yes_color = (200, 80, 80) if yes_rect.collidepoint(mouse_pos) else (180, 60, 60)
            pygame.draw.rect(screen, yes_color, yes_rect, border_radius=8)
            pygame.draw.rect(screen, PANEL_BORDER, yes_rect, 2, border_radius=8)
            yes_text = font_medium.render("ДА (Y)", True, TEXT_COLOR)
            screen.blit(yes_text, (yes_rect.x + 30, yes_rect.y + 15))
            
            # Кнопка Нет
            no_color = (80, 180, 80) if no_rect.collidepoint(mouse_pos) else (60, 160, 60)
            pygame.draw.rect(screen, no_color, no_rect, border_radius=8)
            pygame.draw.rect(screen, PANEL_BORDER, no_rect, 2, border_radius=8)
            no_text = font_medium.render("НЕТ (N)", True, TEXT_COLOR)
            screen.blit(no_text, (no_rect.x + 20, no_rect.y + 15))
            
            # Обработка клика
            if mouse_pressed:
                if yes_rect.collidepoint(mouse_pos):
                    return True
                elif no_rect.collidepoint(mouse_pos):
                    return False
            
            pygame.display.flip()
            clock.tick(60)
        
        return choice
    
    def run_tests(self):
        if not self.current_challenge:
            return
        
        user_code = self.code_editor.get_code()
        self.test_results = self.current_challenge.check_solution(user_code)
        
        if self.current_challenge.get_all_passed(self.test_results):
            self.player.complete_challenge(self.current_challenge_id)
            self.player.add_xp(50)
            self.update_ui()
    
    def next_challenge(self):
        if self.current_challenge_id < get_total_challenges():
            self.current_challenge_id += 1
            self.current_challenge = get_challenge_by_id(self.current_challenge_id)
            
            if self.current_challenge:
                self.code_editor.set_code(self.current_challenge.template)
                self.test_results = []
                self.showing_hints = False
                self.update_ui()
    
    def prev_challenge(self):
        if self.current_challenge_id > 1:
            self.current_challenge_id -= 1
            self.current_challenge = get_challenge_by_id(self.current_challenge_id)
            
            if self.current_challenge:
                self.code_editor.set_code(self.current_challenge.template)
                self.test_results = []
                self.showing_hints = False
                self.update_ui()
    
    def reset_code(self):
        if self.current_challenge:
            self.code_editor.set_code(self.current_challenge.template)
            self.test_results = []
            self.showing_hints = False
    
    def draw(self):
        screen.fill(BACKGROUND)
        
        # Панели
        self.info_panel.draw(screen)
        self.task_panel.draw(screen)
        self.results_panel.draw(screen)
        
        # Метки
        self.player_label.draw(screen)
        self.level_label.draw(screen)
        self.task_label.draw(screen)
        self.challenge_label.draw(screen)
        self.results_label.draw(screen)
        
        # Описание задачи
        if self.current_challenge:
            desc_y = 260
            lines = self.current_challenge.description.split('\n')
            
            for line in lines:
                if len(line) > 40:
                    parts = [line[i:i+40] for i in range(0, len(line), 40)]
                    for part in parts:
                        label = Label(40, desc_y, part, font_small)
                        label.draw(screen)
                        desc_y += 25
                else:
                    label = Label(40, desc_y, line, font_small)
                    label.draw(screen)
                    desc_y += 25
            
            # Подсказки
            if self.showing_hints:
                desc_y += 10
                hint_label = Label(40, desc_y, "ПОДСКАЗКИ:", font_small, WARNING_COLOR)
                hint_label.draw(screen)
                desc_y += 30
                
                for i, hint in enumerate(self.current_challenge.hints):
                    hint_text = f"{i+1}. {hint}"
                    hint_label = Label(50, desc_y, hint_text, font_small, WARNING_COLOR)
                    hint_label.draw(screen)
                    desc_y += 25
        
        # Результаты тестов
        if self.test_results:
            results_y = 730
            for i, result in enumerate(self.test_results[:3]):
                color = SUCCESS_COLOR if result['success'] else ERROR_COLOR
                
                if result['success']:
                    text = f"Тест {i+1}: Пройден"
                else:
                    text = f"Тест {i+1}: Ошибка"
                
                label = Label(40, results_y, text, font_small, color)
                label.draw(screen)
                results_y += 25
        else:
            label = Label(40, 730, "Нажмите 'ЗАПУСТИТЬ' для проверки", font_small, TEXT_SECONDARY)
            label.draw(screen)
        
        # Редактор кода
        self.code_editor.draw(screen)
        
        # Статус редактора
        status = "РЕДАКТОР АКТИВЕН" if self.code_editor.active else "Кликните чтобы писать код"
        status_color = SUCCESS_COLOR if self.code_editor.active else TEXT_SECONDARY
        status_label = Label(400, 90, status, font_small, status_color)
        status_label.draw(screen)
        
        # Кнопки
        self.run_button.draw(screen)
        self.prev_button.draw(screen)
        self.next_button.draw(screen)
        self.reset_button.draw(screen)
        self.hints_button.draw(screen)
        self.menu_button.draw(screen)
        self.exit_button.draw(screen)
        
        # Подсказки горячих клавиш - ОЧЕНЬ НИЗКО (2 см ≈ 75 пикселей)
        hotkeys_y = 745  # Было 670, теперь 745 (опустил на 75 пикселей)
        hotkeys_label = Label(400, hotkeys_y, "F5 - запустить | F1 - сбросить | Ctrl+Tab - дальше | ESC - меню", 
                             font_small, TEXT_SECONDARY)
        hotkeys_label.draw(screen)
        
        # Прогресс игрока еще ниже (почти у самого низа экрана)
        total_challenges = get_total_challenges()
        progress = self.player.get_progress()
        progress_text = f"Прогресс: {progress}% ({len(self.player.completed_challenges)}/{total_challenges})"
        progress_label = Label(400, 775, progress_text, font_small, ACCENT_COLOR)
        progress_label.draw(screen)
        
        pygame.display.flip()
    
    def run_game(self):
        running = True
        while running:
            running = self.handle_events()
            self.draw()
            clock.tick(60)

# Главная функция
def main():
    # Сначала экран ввода имени
    name_input = NameInput()
    getting_name = True
    player_name = None
    
    while getting_name:
        getting_name, player_name = name_input.handle_events()
        name_input.draw()
        clock.tick(60)
    
    if player_name is None:
        player_name = "Игрок"
    
    # Запускаем игру
    game = Game(player_name)
    game.run_game()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()