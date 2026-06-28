# dimensões
WINDOW_WIDTH = 350;
WINDOW_HEIGHT = 700;

BOARD_COLS = 10;
BOARD_ROWS = 20;
BLOCK_SIZE = 35;
BOARD_OFFSET_X = (WINDOW_WIDTH - (BOARD_COLS * BLOCK_SIZE)) // 2;
BOARD_OFFSET_Y = (WINDOW_HEIGHT - (BOARD_ROWS * BLOCK_SIZE)) // 2;

# cores
PASTEL_BG = (245, 235, 220)          
PASTEL_WHITE = (250, 248, 240)       
PASTEL_BLACK = (60, 55, 50)   
C_BOARD = (26, 25, 50)     

PASTEL_CYAN    = (180, 230, 240)     
PASTEL_BLUE    = (170, 200, 240)     
PASTEL_ORANGE  = (255, 210, 180)     
PASTEL_YELLOW  = (255, 240, 180)     
PASTEL_GREEN   = (132, 184, 132)    
PASTEL_PURPLE  = (210, 190, 240)     
PASTEL_RED     = (255, 190, 190)     

COLORS = [
    PASTEL_CYAN,
    PASTEL_BLUE,
    PASTEL_ORANGE,
    PASTEL_YELLOW,
    PASTEL_GREEN,
    PASTEL_PURPLE,
    PASTEL_RED
]

# teclas
CONTROLS = {
    "← →": "Mover",
    "↑": "Girar",
    "↓": "Descer rápido",
    "Espaço": "Queda instantânea"
}

# condição de vitória
WIN_LINES = 30