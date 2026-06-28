import pygame
from modules.config import WINDOW_WIDTH, WINDOW_HEIGHT, CONTROLS, C_BOARD

class Menu:
    def __init__(self, high_score = 0):
        self.selected = 0 # 0 = Iniciar Jogo, 1 = Sair
        self.options = ["Iniciar Jogo", "Sair"]
        self.high_score = high_score
        
    def handle_event(self, event):
        """Lida com os eventos do teclado."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected = (self.selected - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected = (self.selected + 1) % len(self.options)
            elif event.key == pygame.K_RETURN:
                if self.selected == 0:
                    return "PLAY"
                else:
                    return "QUIT"
        return None
    
    def draw(self, surface):
        """Desenha o menu na tela."""
        surface.fill(C_BOARD)
        # title
        font_title = pygame.font.SysFont('Monospace', 68)
        title = font_title.render('TETRIS', True, (125, 122, 194))
        surface.blit(title, (WINDOW_WIDTH // 2 - title.get_width() // 2, 80))
        
        hs_font = pygame.font.SysFont('Monospace', 24)
        hs_text = hs_font.render(f'Score Máximo: {self.high_score}', True, (78, 74, 168))
        surface.blit(hs_text, (WINDOW_WIDTH // 2 - hs_text.get_width() // 2, 200))
        
        # cmds
        font_cmd = pygame.font.SysFont('Monospace', 18)
        y = 350
        for key, desc in CONTROLS.items():
            text = font_cmd.render(f"{key}: {desc}", True, (78, 74, 168))
            surface.blit(text, (WINDOW_WIDTH // 2 - text.get_width() // 2, y))
            y += 30
        
        
        # opções do menu
        font_option = pygame.font.SysFont('Monospace', 38)
        for i, opt in enumerate(self.options):
            color = (78, 74, 168) if i == self.selected else (63, 60, 145)
            opts = font_option.render(opt, True, color)
            surface.blit(opts, (WINDOW_WIDTH // 2 - opts.get_width() // 2, WINDOW_HEIGHT - 200 + i * 60))
            
        # Instruções para o jogador
        font_small = pygame.font.SysFont('Monospace', 12)
        inst = font_small.render('Use ↑↓ para navegar e Enter para selecionar.', True, (63, 60, 145))
        surface.blit(inst, (WINDOW_WIDTH // 2 - inst.get_width() // 2, WINDOW_HEIGHT - 50))
       