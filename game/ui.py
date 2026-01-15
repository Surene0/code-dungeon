"""
UI элементы
"""

import pygame

class Button:
    def __init__(self, x, y, width, height, text, font, 
                 color=(50, 100, 150), hover_color=(70, 120, 180),
                 text_color=(255, 255, 255)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.is_hovered = False
        self.border_radius = 8
    
    def draw(self, surface):
        color = self.hover_color if self.is_hovered else self.color
        
        # Фон кнопки
        pygame.draw.rect(surface, color, self.rect, border_radius=self.border_radius)
        
        # Тень
        shadow_rect = self.rect.move(0, 2)
        pygame.draw.rect(surface, (0, 0, 0, 100), shadow_rect, 
                        border_radius=self.border_radius)
        
        # Текст
        text_surf = self.font.render(self.text, True, self.text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
    
    def update(self, mouse_pos, mouse_pressed):
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        return self.is_hovered and mouse_pressed

class Panel:
    def __init__(self, x, y, width, height, color=(20, 25, 35), border_color=(40, 50, 70)):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.border_color = border_color
        self.border_radius = 12
    
    def draw(self, surface):
        # Тень панели
        shadow_rect = self.rect.move(2, 2)
        pygame.draw.rect(surface, (0, 0, 0, 50), shadow_rect, 
                        border_radius=self.border_radius)
        
        # Основная панель
        pygame.draw.rect(surface, self.color, self.rect, border_radius=self.border_radius)
        
        # Рамка
        pygame.draw.rect(surface, self.border_color, self.rect, 2, border_radius=self.border_radius)

class Label:
    def __init__(self, x, y, text, font, color=(230, 230, 230), max_width=None):
        self.x = x
        self.y = y
        self.text = text
        self.font = font
        self.color = color
        self.max_width = max_width
    
    def draw(self, surface):
        text_surf = self.font.render(self.text, True, self.color)
        surface.blit(text_surf, (self.x, self.y))
    
    def set_text(self, text):
        self.text = text