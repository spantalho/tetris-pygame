import pygame
import os
from typing import Dict, Optional

class MusicHandler:
    """Gerencia a música de fundo do jogo."""
    
    def __init__(self, music_map: Dict[str, str], initial_state: Optional[str] = None):
        """ 
        Inicializa o MusicHandler com um mapa de sons e um estado inicial opcional.
        """        
        self.music_map = music_map
        self.current_state = None
        self.current_music_path = None
        self.is_paused = False
        
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        
        if initial_state is not None:
            self.play(initial_state)
    
    def play(self, state: str, fade_ms: int = 0) -> bool:
        """
        Toca um som correspondente ao estado fornecido.
        Retorna True se a música foi iniciada com sucesso, False caso contrário.
        """
        if state not in self.music_map:
            print(f"Estado '{state}' não encontrado no mapa de músicas.")
            return False
        
        music_path = self.music_map[state] 
        
        if (self.current_state == state and
            pygame.mixer.music.get_busy() and
            not self.is_paused):
            return True
        
        try:
            if not os.path.exists(music_path):
                print(f"Arquivo de música '{music_path}' não encontrado.")
                return False
            
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.play(-1, fade_ms=fade_ms)
            self.current_state = state
            self.current_music_path = music_path
            self.is_paused = False
            return True
        except pygame.error as e:
            print(f"Erro ao tocar a música '{music_path}': {e}")
            return False
    
    def stop(self, fade_ms: int = 0):
        """Para a música atual (com fade opcional)."""
        if fade_ms > 0:
            pygame.mixer.music.fadeout(fade_ms)
        else:
            pygame.mixer.music.stop()
        self.current_state = None
        self.current_music_path = None
        self.is_paused = False
    
    def pause(self): 
        """Pausa a música atual."""
        if pygame.mixer.music.get_busy() and not self.is_paused:
            pygame.mixer.music.pause()
            self.is_paused = True
    
    def resume(self):
        """Retoma a música atual se estiver pausada."""
        if self.is_paused:
            pygame.mixer.music.unpause()
            self.is_paused = False
    
    def set_volume(self, volume: float):
        """Define o volume da música (0.0 a 1.0)."""
        if 0.0 <= volume <= 1.0:
            pygame.mixer.music.set_volume(volume)
        else:
            print("Volume deve estar entre 0.0 e 1.0.")
    
    def get_volume(self) -> float:
        """Retorna o volume atual."""
        return pygame.mixer.music.get_volume()

    def is_playing(self) -> bool:
        """Retorna True se a música está tocando."""
        return pygame.mixer.music.get_busy() and not self.is_paused

    def get_current_state(self) -> Optional[str]:
        """Retorna o estado a música atual."""
        return self.current_state

    def reload(self):
        """Recarrega a música atual"""
        if self.current_state is not None:
            self.play(self.current_state)