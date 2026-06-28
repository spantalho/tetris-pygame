import pygame
import os
from typing import Dict

class SoundHandler:
    """
    Gerencia os SFX para o jogo.
    """
    def __init__(self, sound_map: Dict[str, str]):
        """
        :param sound_map: dicionário {nome_do_efeito: caminho_do_arquivo}
        """
        pygame.mixer.init()
        self.sounds = {}
        self.sound_map = sound_map
        self.load_sounds()

    def load_sounds(self):
        """Carrega todos os sons do mapa."""
        for name, path in self.sound_map.items():
            try:
                if not os.path.exists(path):
                    print(f"SoundHandler: arquivo '{path}' não encontrado para o som '{name}'.")
                    continue
                sound = pygame.mixer.Sound(path)
                self.sounds[name] = sound
            except pygame.error as e:
                print(f"SoundHandler: erro ao carregar '{path}': {e}")

    def play(self, sound_name: str, volume: float = 1.0) -> bool:
        """
        Toca um efeito sonoro pelo nome.
        Retorna True se tocou, False se não encontrou ou erro.
        """
        if sound_name in self.sounds:
            self.sounds[sound_name].set_volume(volume)
            self.sounds[sound_name].play()
            return True
        else:
            print(f"SoundHandler: som '{sound_name}' não encontrado.")
            return False

    def set_volume(self, sound_name: str, volume: float):
        """Ajusta o volume de um som específico."""
        if sound_name in self.sounds:
            self.sounds[sound_name].set_volume(volume)

    def set_all_volumes(self, volume: float):
        """Ajusta o volume de todos os sons."""
        for sound in self.sounds.values():
            sound.set_volume(volume)