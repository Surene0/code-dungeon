"""
Игрок и сохранения
"""

import json
import os

class Player:
    def __init__(self, name="Игрок"):
        self.name = name
        self.level = 1
        self.xp = 0
        self.completed_challenges = []
        self.current_challenge = 1
    
    def add_xp(self, amount):
        self.xp += amount
        level_up = False
        while self.xp >= self.level * 100:
            self.xp -= self.level * 100
            self.level += 1
            level_up = True
        return level_up
    
    def complete_challenge(self, challenge_id):
        if challenge_id not in self.completed_challenges:
            self.completed_challenges.append(challenge_id)
            self.current_challenge = max(self.current_challenge, challenge_id + 1)
    
    def get_progress(self):
        """Рассчитывает процент выполнения"""
        try:
            # Динамический импорт чтобы избежать циклических импортов
            from game.challenges import get_total_challenges
            total = get_total_challenges()
            completed = len(self.completed_challenges)
            return int((completed / total) * 100) if total > 0 else 0
        except:
            # Если импорт не работает, считаем что 21 задача
            total = 21
            completed = len(self.completed_challenges)
            return int((completed / total) * 100) if total > 0 else 0

class SaveManager:
    def __init__(self, save_dir="saves"):
        self.save_dir = save_dir
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)
    
    def save_game(self, player, slot=1):
        data = {
            'name': player.name,
            'level': player.level,
            'xp': player.xp,
            'completed_challenges': player.completed_challenges,
            'current_challenge': player.current_challenge
        }
        
        filename = os.path.join(self.save_dir, f"save_{slot}.json")
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return filename
    
    def load_game(self, slot=1):
        filename = os.path.join(self.save_dir, f"save_{slot}.json")
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            player = Player(data['name'])
            player.level = data['level']
            player.xp = data['xp']
            player.completed_challenges = data['completed_challenges']
            player.current_challenge = data['current_challenge']
            return player
        return None