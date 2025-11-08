import re
from typing import Dict, List

def detector_intenciones(mensaje: str) -> Dict:
    """Detecta la intención del mensaje del usuario"""
    mensaje_lower = mensaje.lower()
    
    # Patrones para cada tipo de intención
    patrones = {
        'recomendacion': [
            r'recomi[ée]ndame', r'recomendaciones', r'm[úu]sica para',
            r'canciones para', r'quiero escuchar', r'necesito m[úu]sica',
            r'estoy (feliz|triste|emocionado|nost[áa]lgico|enamorado)',
            r'para (estudiar|dormir|ejercicio|fiesta|relajarme)',
            r'puedes recomendar', r'sugiere'
        ],
        'informacion_artista': [
            r'qu[ií][ée]n es', r'informaci[óo]n de', r'biograf[ií]a de',
            r'datos de', r'historia de', r'artista', r'qué sabes de',
            r'hablame de', r'cuéntame de'
        ],
        'discografia': [
            r'discograf[ií]a', r'[áa]lbumes de', r'discos de',
            r'canciones de', r'[ée]xitos de', r'[áa]lbum',
            r'temas de', r'top canciones de'
        ],
        'informacion_genero': [
            r'g[ée]nero', r'qu[ée] es', r'historia del',
            r'or[ií]genes del', r'caracter[ií]sticas del',
            r'música (rock|pop|reggaeton|jazz|salsa)',
            r'definici[óo]n de'
        ]
    }
    
    for intencion, lista_patrones in patrones.items():
        for patron in lista_patrones:
            if re.search(patron, mensaje_lower):
                return {
                    'intencion': intencion,
                    'confianza': 0.9,
                    'entidades': extraer_entidades(mensaje_lower)
                }
    
    # Intención por defecto
    return {
        'intencion': 'conversacion_general',
        'confianza': 0.5,
        'entidades': extraer_entidades(mensaje_lower)
    }

def extraer_entidades(mensaje: str) -> Dict:
    """Extrae entidades del mensaje"""
    mensaje_lower = mensaje.lower()
    
    entidades = {
        'artistas': [],
        'generos': [],
        'epocas': []
    }
    
    # Artistas conocidos
    artistas_populares = [
        'bad bunny', 'karol g', 'taylor swift', 'shakira', 'the beatles',
        'ed maverick', 'daft punk', 'michael jackson', 'queen', 'metallica',
        'ariana grande', 'drake', 'weeknd', 'coldplay', 'bruno mars'
    ]
    
    # Géneros musicales
    generos_musicales = [
        'rock', 'pop', 'reggaeton', 'jazz', 'salsa', 'balada',
        'electrónica', 'hip hop', 'rap', 'clásica', 'metal',
        'indie', 'folk', 'r&b', 'reggae'
    ]
    
    # Épocas
    epocas = [
        r'80[ss]', r'90[ss]', r'2000[ss]', r'años 80', r'años 90',
        r'siglo xx', r'clásic[ao]', r'actual', r'moderno'
    ]
    
    # Buscar artistas
    for artista in artistas_populares:
        if artista in mensaje_lower:
            entidades['artistas'].append(artista)
    
    # Buscar géneros
    for genero in generos_musicales:
        if genero in mensaje_lower:
            entidades['generos'].append(genero)
    
    # Buscar épocas
    for epoca in epocas:
        if re.search(epoca, mensaje_lower):
            entidades['epocas'].append(epoca)
    
    return entidades