def calcular_riesgo_bovino(temp, hum, casos_previos=0):
    """
    Algoritmo Prescriptivo SIRIUS:
    Fusiona Clima + Datos Institucionales
    """
    score = 0
    
    # --- Lógica Climática ---
    if hum > 75: score += 40  # Riesgo de hongos/bacterias
    if temp > 28: score += 30 # Estrés calórico
    
    # --- Impacto Institucional (Universidades/Gobierno) ---
    if casos_previos > 0:
        score += 25  # Alerta preventiva por antecedentes
        if casos_previos > 3:
            score += 25 # Alerta crítica por brote activo
            
    # Determinación del nivel
    if score >= 75: return "ALTO"
    if score >= 40: return "MEDIO"
    return "BAJO"