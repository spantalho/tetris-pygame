import pygame
from modules.database import update_high_score
from modules.board import Board
from modules.config import WIN_LINES, WINDOW_WIDTH

class Game:
    def __init__(self, sound_handler, high_score=0):
        self.sound_handler = sound_handler
        self.board = Board(sound_handler)
        self.board.spawn_piece()
        
        self.high_score = high_score
        self.db_updated = False
        
        self.score = 0
        self.level = 1
        self.fall_time = 0
        self.fall_speed = 500 # nível 1
        self.running = True
        self.paused = False
    
    def update(self, dt):
        """Atualiza o jogo a cada quadro."""
        
        self.score = self.board.lines_cleared * 100
        
        if not self.running or self.board.game_over or self.board.victory or self.paused:
            if not self.db_updated:
                if self.score > self.high_score:
                    update_high_score(self.score)
                    self.high_score = self.score
                self.db_updated = True
            return
        
        self.board.update_clear_animation(dt)
        
        if self.board.clear_animation_active:
            return
        
        self.fall_time += dt
        if self.fall_time >= self.fall_speed:
            self.fall_time = 0
            self.board.move_down()
        
        self.level = self.board.lines_cleared // 5 + 1
        self.fall_speed = max(100, 500 - (self.level - 1) + 50) # aumenta a velocidade a cada nível
        
    def handle_event(self, event):
        """Lida com os eventos do teclado."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                self.board.move_left()
            elif event.key == pygame.K_RIGHT:
                self.board.move_right()
            elif event.key == pygame.K_DOWN:
                self.board.move_down()
            elif event.key == pygame.K_UP:
                self.board.rotate()
            elif event.key == pygame.K_SPACE:
                self.board.hard_drop()
            elif event.key == pygame.K_p:
                self.paused = not self.paused
                  
    def draw(self, surface):
        """Desenha o estado autal do jogo na tela."""
        # surface.fill((101, 146, 135)) 
        self.board.draw(surface)
        
        font = pygame.font.SysFont('Monospace', 14)
        
        textos = [
            ("High Score", self.high_score, (255, 255, 200)),
            ("Score", self.score, (255, 255, 255)),
            (f"Linhas: {self.board.lines_cleared}/{WIN_LINES}", None, (255, 255, 255)),
            (f"Level: {self.level}", None, (255, 255, 255))
        ]

        spacing = 4
        y = 10
        x = WINDOW_WIDTH 

        for texto, valor, cor in textos:
            if valor is not None:
                label = f"{texto}: {valor}"
            else:
                label = texto
            rendered = font.render(label, True, cor)
            surface.blit(rendered, (x - rendered.get_width() - 20, y))
            y += rendered.get_height() + spacing
        
        if self.board.game_over:
            go_font = pygame.font.SysFont('Monospace', 48)
            go_text = go_font.render('GAME OVER', True, (125, 122, 194))
            surface.blit(go_text, (WINDOW_WIDTH // 2 - go_text.get_width() // 2, 250))
            
            restart_text = font.render('Pressione R para reiniciar', True, (78, 74, 168))
            surface.blit(restart_text, (WINDOW_WIDTH // 2 - restart_text.get_width() // 2, 320))
        elif self.board.victory:
            v_font = pygame.font.SysFont('Monospace', 48)
            v_text = v_font.render('VITÓRIA!', True, (125, 122, 194))
            surface.blit(v_text, (WINDOW_WIDTH // 2 - v_text.get_width() // 2, 250))
            
            restart_text = font.render('Pressione R para reiniciar', True, (78, 74, 168))
            surface.blit(restart_text, (WINDOW_WIDTH // 2 - restart_text.get_width() // 2, 320))
                
            