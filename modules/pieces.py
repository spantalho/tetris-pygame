SHAPES = [
    # I
    [(0,0), (1,0), (2,0), (3,0)],
    # O
    [(0,0), (1,0), (0,1), (1,1)],
    # T
    [(0,0), (1,0), (2,0), (1,1)],
    # S
    [(1,0), (2,0), (0,1), (1,1)],
    # Z
    [(0,0), (1,0), (1,1), (2,1)],
    # L
    [(0,0), (0,1), (0,2), (1,2)],
    # J
    [(1,0), (1,1), (1,2), (0,2)]
]

def rotate_pieces(piece):
    """Rotaciona uma peça 90 graus no sentido horário."""
    rotated = [(-y, x) for x, y in piece]
    min_x = min(x for x, y in rotated)
    min_y = min(y for x, y in rotated)
    normalized = [(x - min_x, y - min_y) for x, y in rotated]
    return normalized