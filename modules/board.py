import pygame
from modules.config import BLOCK_SIZE, BOARD_COLS, BOARD_OFFSET_X, BOARD_OFFSET_Y, BOARD_ROWS, PASTEL_BLACK, C_BOARD, WIN_LINES, COLORS
from modules.pieces import SHAPES, rotate_pieces

class Board:
    def __init__(self, sound_handler):
        self.sound_handler = sound_handler
        self.grid = [[0 for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]
        self.current_piece = None
        self.current_color = 0; # índice da cor
        self.current_x = 0
        self.current_y = 0
        
        self.lines_cleared = 0
        self.lines_to_clear = []
        self.clear_animation_active = False
        
        self.game_over = False
        self.victory = False
        
        self.FADE_DURATION = 300
    
    def spawn_piece(self):
        """Gera uma nova peça aleatória e verifica se há colisão inicial."""
        import random
        shape_index = random.randint(0, len(SHAPES) - 1)
        self.current_piece = SHAPES[shape_index][:]
        self.current_color = shape_index + 1  # índice da cor (1 a 7)
        self.current_x = BOARD_COLS // 2 - 2
        self.current_y = 0
        
        if self.check_collision(self.current_piece, self.current_x, self.current_y):
            self.game_over = True
            self.sound_handler.play("game_over")
            return False
        
        return True
    
    def check_collision(self, piece, offset_x, offset_y):
        """Verifica se a peça colide com o tabuleiro ou outras peças."""
        for (x, y) in piece:
            grid_x = offset_x + x
            grid_y = offset_y + y
            if grid_x < 0 or grid_x >= BOARD_COLS or grid_y < 0 or grid_y >= BOARD_ROWS:
                return True  # colisão com as bordas do tabuleiro
            if grid_y < 0:
                continue  # permite que a peça comece acima do tabuleiro
            if self.grid[grid_y][grid_x] != 0:
                return True  # colisão com outra peça
        return False
    
    def lock_piece(self):
        """Trava a peça atual no tabuleiro e verifica linhas completas."""
        for (x, y) in self.current_piece:
            grid_x = self.current_x + x
            grid_y = self.current_y + y
            if grid_y < 0: 
                self.game_over = True  # verifica se há game-over ao travar a peça
                return
            self.grid[grid_y][grid_x] = self.current_color  # define a cor da peça no tabuleiro
        
        self.clear_lines()
        # gerar a próxima peça
        self.spawn_piece()
        
    def clear_lines(self):
        """Verifica e remove linhas completas e atualiza pontuação."""
        lines_removed = 0
        
        for row in range(BOARD_ROWS-1, -1, -1):
            if all(self.grid[row][col] != 0 for col in range(BOARD_COLS)):
                # remove a linha
                # del self.grid[row]
                # self.grid.insert(0, [0 for _ in range(BOARD_COLS)])
                self.lines_to_clear.append(row)
                lines_removed += 1
                
        if lines_removed > 0:
            self.sound_handler.play("line_clear")
            self.clear_animation_active = True
            self._fade_timer = 0.0
    
    def update_clear_animation(self, dt):
        if not self.clear_animation_active or not self.lines_to_clear:
            return
        
        self._fade_timer += dt 
        progress = min(self._fade_timer / self.FADE_DURATION, 1.0)
                
        if progress >= 1.0:
            for row in sorted(self.lines_to_clear, reverse=True):
                del self.grid[row]
                self.grid.insert(0, [0 for _ in range(BOARD_COLS)])
            
            self.lines_cleared += len(self.lines_to_clear)
            self.lines_to_clear.clear()
            self.clear_animation_active = False
            del self._fade_timer
            
            if self.lines_cleared >= WIN_LINES:
                self.victory = True
                self.sound_handler.play("victory")
                self.grid = [[0 for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]

              
    def move_left(self):
        """Move a peça atual para a esquerda, se possível."""
        if not self.game_over and not self.victory:
            if not self.check_collision(self.current_piece, self.current_x - 1, self.current_y):
                self.current_x -= 1
            
    def move_right(self):
        """Move a peça atual para a direita, se possível."""
        if not self.game_over and not self.victory:
            if not self.check_collision(self.current_piece, self.current_x + 1, self.current_y):
                self.current_x += 1
                
    def move_down(self):
        """Move a peça atual para baixo, se possível. Se não for possível, trava a peça."""
        if not self.game_over and not self.victory:
            if not self.check_collision(self.current_piece, self.current_x, self.current_y + 1):
                self.current_y += 1
                return True
            else:
                self.lock_piece()
                return False
            
    def hard_drop(self):
        """Move a peça atual para baixo até que não seja mais possível."""
        if not self.game_over and not self.victory:
            while not self.check_collision(self.current_piece, self.current_x, self.current_y + 1):
                self.current_y += 1
            self.lock_piece()
            self.sound_handler.play("drop")
    
    def rotate(self):
        """Rotaciona a peça atual se possível."""
        if not self.game_over and not self.victory and self.current_piece is not None:
            rotated = rotate_pieces(self.current_piece)
            if not self.check_collision(rotated, self.current_x, self.current_y):
                self.current_piece = rotated
                self.sound_handler.play("rotation")
                
    def draw(self, surface):
        clearing_rows = set(self.lines_to_clear) if self.clear_animation_active else set()

        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if row in clearing_rows:
                    continue
                color_index = self.grid[row][col]
                if color_index != 0:
                    color = COLORS[color_index - 1]
                else:
                    color = C_BOARD
                rect = pygame.Rect(
                    BOARD_OFFSET_X + col * BLOCK_SIZE,
                    BOARD_OFFSET_Y + row * BLOCK_SIZE,
                    BLOCK_SIZE, BLOCK_SIZE
                )
                pygame.draw.rect(surface, color, rect)
                pygame.draw.rect(surface, PASTEL_BLACK, rect, 1)

        # desenha peça fantasma
        if self.current_piece is not None and not self.game_over:
            ghost_y = self.current_y
            while not self.check_collision(self.current_piece, self.current_x, ghost_y + 1):
                ghost_y += 1
            for (x, y) in self.current_piece:
                grid_x = self.current_x + x
                grid_y = ghost_y + y
                if grid_y >= 0:
                    rect = pygame.Rect(
                        BOARD_OFFSET_X + grid_x * BLOCK_SIZE,
                        BOARD_OFFSET_Y + grid_y * BLOCK_SIZE,
                        BLOCK_SIZE, BLOCK_SIZE
                    )
                    pygame.draw.rect(surface, (71, 69, 140), rect, 2)

        # desenha a peça atual
        if self.current_piece is not None and not self.game_over and not self.victory:
            color = COLORS[self.current_color - 1]
            for (x, y) in self.current_piece:
                grid_x = self.current_x + x
                grid_y = self.current_y + y
                if grid_y >= 0:
                    rect = pygame.Rect(
                        BOARD_OFFSET_X + grid_x * BLOCK_SIZE,
                        BOARD_OFFSET_Y + grid_y * BLOCK_SIZE,
                        BLOCK_SIZE, BLOCK_SIZE
                    )
                    pygame.draw.rect(surface, color, rect)
                    pygame.draw.rect(surface, PASTEL_BLACK, rect, 1)

        if self.clear_animation_active and self.lines_to_clear:
            progress = min(self._fade_timer / self.FADE_DURATION, 1.0)
            alpha = int(255 * (1 - progress))

            for row in self.lines_to_clear:
                line_surf = pygame.Surface((BLOCK_SIZE * BOARD_COLS, BLOCK_SIZE), pygame.SRCALPHA)
                for col in range(BOARD_COLS):
                    color_index = self.grid[row][col]
                    if color_index != 0:
                        color = COLORS[color_index - 1]
                    else:
                        continue
                    color_with_alpha = (*color, alpha)
                    rect = pygame.Rect(col * BLOCK_SIZE, 0, BLOCK_SIZE, BLOCK_SIZE)
                    pygame.draw.rect(line_surf, color_with_alpha, rect)
                    pygame.draw.rect(line_surf, (*PASTEL_BLACK, alpha), rect, 1)
                surface.blit(line_surf, (BOARD_OFFSET_X, BOARD_OFFSET_Y + row * BLOCK_SIZE))