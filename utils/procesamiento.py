import re
from typing import List, Dict

def limpiar_texto(texto: str) -> str:
    """Limpia y normaliza el texto"""
    if not texto:
        return ""
    
    # Eliminar espacios extras y normalizar
    texto = re.sub(r'\s+', ' ', texto.strip())
    
    # Corregir caracteres comunes
    correcciones = {
        'Ã¡': 'á', 'Ã©': 'é', 'Ã­': 'í', 'Ã³': 'ó', 'Ãº': 'ú',
        'Ã±': 'ñ', 'Ã': 'Á', 'Ã': 'É', 'Ã': 'Í', 'Ã': 'Ó', 'Ã': 'Ú',
        'Ã': 'Ñ'
    }
    
    for incorrecto, correcto in correcciones.items():
        texto = texto.replace(incorrecto, correcto)
    
    return texto

def extraer_artista_mencionado(texto: str, artistas_conocidos: List[str]) -> str:
    """Extrae el artista mencionado en el texto"""
    texto_lower = texto.lower()
    
    for artista in artistas_conocidos:
        if artista in texto_lower:
            return artista
    
    return ""

def calcular_similitud(texto1: str, texto2: str) -> float:
    """Calcula similitud simple entre dos textos"""
    palabras1 = set(texto1.lower().split())
    palabras2 = set(texto2.lower().split())
    
    if not palabras1 or not palabras2:
        return 0.0
    
    interseccion = len(palabras1.intersection(palabras2))
    union = len(palabras1.union(palabras2))
    
    return interseccion / union if union > 0 else 0.0