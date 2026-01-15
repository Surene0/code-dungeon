"""
Редактор кода
"""

import pygame

class CodeEditor:
    def __init__(self, x, y, width, height, font_size=22):
        self.rect = pygame.Rect(x, y, width, height)
        self.font = pygame.font.SysFont("Consolas", font_size)
        self.code_lines = [""]
        self.current_line = 0
        self.cursor_pos = 0
        self.active = True
        self.line_height = 30
        
    def set_code(self, code):
        if code:
            self.code_lines = code.split('\n')
            if not self.code_lines:
                self.code_lines = [""]
        else:
            self.code_lines = [""]
        self.current_line = 0
        self.cursor_pos = 0
    
    def get_code(self):
        return '\n'.join(self.code_lines)
    
    def handle_event(self, event):
        if not self.active:
            return False
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                line = self.code_lines[self.current_line]
                left = line[:self.cursor_pos]
                right = line[self.cursor_pos:]
                self.code_lines[self.current_line] = left
                self.code_lines.insert(self.current_line + 1, right)
                self.current_line += 1
                self.cursor_pos = 0
                return True
                
            elif event.key == pygame.K_BACKSPACE:
                if self.cursor_pos > 0:
                    line = self.code_lines[self.current_line]
                    self.code_lines[self.current_line] = line[:self.cursor_pos-1] + line[self.cursor_pos:]
                    self.cursor_pos -= 1
                elif self.current_line > 0:
                    prev = self.code_lines[self.current_line-1]
                    current = self.code_lines[self.current_line]
                    self.code_lines[self.current_line-1] = prev + current
                    del self.code_lines[self.current_line]
                    self.current_line -= 1
                    self.cursor_pos = len(prev)
                return True
                
            elif event.key == pygame.K_UP:
                if self.current_line > 0:
                    self.current_line -= 1
                    self.cursor_pos = min(self.cursor_pos, len(self.code_lines[self.current_line]))
                return True
                
            elif event.key == pygame.K_DOWN:
                if self.current_line < len(self.code_lines) - 1:
                    self.current_line += 1
                    self.cursor_pos = min(self.cursor_pos, len(self.code_lines[self.current_line]))
                return True
                
            elif event.key == pygame.K_LEFT:
                if self.cursor_pos > 0:
                    self.cursor_pos -= 1
                elif self.current_line > 0:
                    self.current_line -= 1
                    self.cursor_pos = len(self.code_lines[self.current_line])
                return True
                
            elif event.key == pygame.K_RIGHT:
                if self.cursor_pos < len(self.code_lines[self.current_line]):
                    self.cursor_pos += 1
                elif self.current_line < len(self.code_lines) - 1:
                    self.current_line += 1
                    self.cursor_pos = 0
                return True
                
            elif event.key == pygame.K_TAB:
                line = self.code_lines[self.current_line]
                self.code_lines[self.current_line] = line[:self.cursor_pos] + "    " + line[self.cursor_pos:]
                self.cursor_pos += 4
                return True
                
            else:
                if event.unicode and event.unicode.isprintable():
                    line = self.code_lines[self.current_line]
                    self.code_lines[self.current_line] = line[:self.cursor_pos] + event.unicode + line[self.cursor_pos:]
                    self.cursor_pos += 1
                    return True
                    
        return False
    
    def handle_mouse_click(self, pos):
        if self.rect.collidepoint(pos):
            self.active = True
            
            rel_y = pos[1] - self.rect.y
            line_idx = rel_y // self.line_height
            
            if 0 <= line_idx < len(self.code_lines):
                self.current_line = line_idx
                
                rel_x = pos[0] - self.rect.x - 10
                line_text = self.code_lines[line_idx]
                
                cursor_pos = 0
                for i in range(len(line_text)):
                    text_width = self.font.size(line_text[:i])[0]
                    if text_width >= rel_x:
                        break
                    cursor_pos = i + 1
                
                self.cursor_pos = min(cursor_pos, len(line_text))
            
            return True
        else:
            self.active = False
            return False
    
    def draw(self, surface):
        pygame.draw.rect(surface, (20, 25, 35), self.rect)
        pygame.draw.rect(surface, (50, 60, 80), self.rect, 2)
        
        max_lines = (self.rect.height - 10) // self.line_height
        
        for i in range(min(len(self.code_lines), max_lines)):
            y = self.rect.y + i * self.line_height + 5
            
            if i == self.current_line and self.active:
                pygame.draw.rect(surface, (40, 50, 70), 
                               (self.rect.x, self.rect.y + i * self.line_height, 
                                self.rect.width, self.line_height))
            
            line_text = self.code_lines[i]
            text_surf = self.font.render(line_text, True, (220, 220, 220))
            surface.blit(text_surf, (self.rect.x + 10, y))
        
        if self.active:
            line_text = self.code_lines[self.current_line]
            text_before_cursor = line_text[:self.cursor_pos]
            cursor_x = self.rect.x + 10 + self.font.size(text_before_cursor)[0]
            cursor_y = self.rect.y + self.current_line * self.line_height + 5
            cursor_h = self.font.get_height()
            
            pygame.draw.line(surface, (255, 255, 255),
                           (cursor_x, cursor_y),
                           (cursor_x, cursor_y + cursor_h), 2)