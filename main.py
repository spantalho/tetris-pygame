import pygame
import sys
import os
from modules.config import WINDOW_WIDTH, WINDOW_HEIGHT, C_BOARD
from modules.menu import Menu
from modules.game import Game
from modules.music_handler import MusicHandler
from modules.sound_handler import SoundHandler
from modules.database import init_db, get_high_score

def main():
    pygame.init()
    pygame.key.set_repeat(200, 50)
    
    init_db()
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # estados
    MENU = 0
    PLAYING = 1
    GAME_OVER = 2
    VICTORY = 3
    PAUSED = 4
    
    MUSIC_MAP = {
        MENU: os.path.join(BASE_DIR, "assets", "music", "menu.mp3"),
        PLAYING: os.path.join(BASE_DIR, "assets", "music", "level1.mp3"),
    }
    
    SOUND_MAP = {
    "drop": os.path.join(BASE_DIR, "assets", "sound", "drop.mp3"),
    "line_clear": os.path.join(BASE_DIR, "assets", "sound", "line_clear.mp3"),
    "rotation": os.path.join(BASE_DIR, "assets", "sound", "rotation.mp3"),
    "hold": os.path.join(BASE_DIR, "assets", "sound", "hold.mp3"),
    "game_over": os.path.join(BASE_DIR, "assets", "sound", "game_over.mp3"),
    "victory": os.path.join(BASE_DIR, "assets", "sound", "tetris_clear.mp3"),
    }

    sound_handler = SoundHandler(SOUND_MAP)
    sound_handler.set_all_volumes(0.7)
    
    window = pygame.Window(
        title="Tetris (demo) | RU: 5301020",
        size=(WINDOW_WIDTH, WINDOW_HEIGHT),
        resizable=False,
        position=pygame.WINDOWPOS_CENTERED
    )
    
    music_handler = MusicHandler(MUSIC_MAP, initial_state=MENU)  # inicia com MENU
    music_handler.set_volume(0.3)
    
    clock = pygame.time.Clock()
    screen = window.get_surface()
    
    high_score = get_high_score()
    
    state = MENU
    previous_state = None
    menu = Menu(high_score=high_score)
    game = None
    
    running = True
    while running:
        dt = clock.tick(60) 
        
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False
        
        if state != previous_state:
            previous_state = state
            if state in MUSIC_MAP:
                music_handler.play(state, fade_ms=1000)
            else:
                music_handler.stop()
        
        screen.fill(C_BOARD)
        
        if state == MENU:
            for event in events:
                action = menu.handle_event(event)
                if action == "PLAY":
                    game = Game(sound_handler, high_score=high_score)
                    state = PLAYING
                elif action == "QUIT":
                    running = False
            menu.draw(screen)
        
        elif state == PLAYING:
            for event in events:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    game = Game(sound_handler)
                else:
                    game.handle_event(event)
            game.update(dt)
            game.draw(screen)
            
            if game.board.game_over:
                state = GAME_OVER
            elif game.board.victory:
                state = VICTORY
        
        elif state == GAME_OVER or state == VICTORY:
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        game = Game(sound_handler)
                        state = PLAYING
                    elif event.key == pygame.K_m:
                        state = MENU
            game.draw(screen)
        
        window.flip()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()