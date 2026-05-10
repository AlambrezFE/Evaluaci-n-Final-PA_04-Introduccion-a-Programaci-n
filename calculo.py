# Elaborado por: Flores Enao Eduardo Andre
# Módulo de funciones para cálculos de capacitancia equivalente

def calc_serie(c1, c2, c3):
    # Fórmula: 1/Ceq = 1/C1 + 1/C2 + 1/C3
    return 1 / ((1/c1) + (1/c2) + (1/c3))

def calc_paralelo(c1, c2, c3):
    # Fórmula: Ceq = C1 + C2 + C3
    return c1 + c2 + c3

def calc_serie_paralelo(c1, c2, c3):
    # C1 y C2 en serie, luego en paralelo con C3
    c_serie_12 = 1 / ((1/c1) + (1/c2))
    return c_serie_12 + c3  # Ceq = C12 + C3

def calc_paralelo_serie(c1, c2, c3):
    # C1 y C2 en paralelo, luego en serie con C3
    c_para_12 = c1 + c2
    return 1 / ((1/c_para_12) + (1/c3))



