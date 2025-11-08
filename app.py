from flask import Flask, render_template, request, jsonify
from agente_musical_conversacional import agente_musical
import os
from dotenv import load_dotenv
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
load_dotenv()

# Verificar que el agente esté funcionando
try:
    # Probar el agente con una consulta simple
    test_result = agente_musical.procesar_consulta("Hola")
    if test_result['success']:
        logger.info("✅ Agente musical funcionando correctamente")
    else:
        logger.error("❌ El agente musical no está funcionando")
        agente_musical = None
except Exception as e:
    logger.error(f"❌ Error inicializando agente: {e}")
    agente_musical = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/procesar_mensaje', methods=['POST'])
def procesar_mensaje():
    if not agente_musical:
        return jsonify({
            'success': False,
            'error': 'El agente musical no está disponible en este momento. Por favor, recarga la página.'
        })
    
    data = request.json
    mensaje = data.get('mensaje', '').strip()
    
    if not mensaje:
        return jsonify({
            'success': False,
            'error': 'Por favor, escribe un mensaje.'
        })
    
    try:
        logger.info(f"💬 Mensaje recibido: '{mensaje}'")
        
        # Usar el agente LLM para procesar CUALQUIER consulta
        resultado = agente_musical.procesar_consulta(mensaje)
        
        if resultado['success']:
            return jsonify({
                'success': True,
                'respuesta': resultado['respuesta'],
                'tipo': resultado['tipo'],
                'proveedor': resultado['proveedor']
            })
        else:
            return jsonify({
                'success': False,
                'error': resultado['error']
            })
            
    except Exception as e:
        logger.error(f"❌ Error procesando mensaje: {e}")
        return jsonify({
            'success': False,
            'error': f'Ocurrió un error inesperado: {str(e)}'
        })

@app.route('/iniciar_conversacion', methods=['POST'])
def iniciar_conversacion():
    """Maneja los botones de inicio de conversación contextual"""
    if not agente_musical:
        return jsonify({
            'success': False,
            'error': 'El agente musical no está disponible en este momento.'
        })
    
    data = request.json
    tipo = data.get('tipo', '').strip()
    
    logger.info(f"🎯 Iniciando conversación contextual de tipo: '{tipo}'")
    
    # Configurar contexto según el tipo
    contextos = {
        'gustos': {
            'pregunta': '🎸 ¡Excelente! Cuéntame sobre tus gustos musicales...',
            'ejemplos': 'Ejemplos: "rock clásico", "pop actual", "reggaeton", "jazz relajante"',
            'placeholder': 'Describe tu estilo musical favorito...',
            'tipo': 'gustos'
        },
        'estado_animo': {
            'pregunta': '😊 ¿Cómo te sientes hoy? Dime tu estado de ánimo...',
            'ejemplos': 'Ejemplos: "estoy feliz", "me siento triste", "estoy nostálgico", "necesito energía"',
            'placeholder': 'Describe cómo te sientes...',
            'tipo': 'estado_animo'
        },
        'ocasion': {
            'pregunta': '🎉 ¿Para qué ocasión necesitas música?',
            'ejemplos': 'Ejemplos: "para estudiar", "para una fiesta", "para hacer ejercicio", "para relajarme"',
            'placeholder': 'Describe la ocasión...',
            'tipo': 'ocasion'
        },
        'recomendaciones_generales': {
            'pregunta': '🎵 ¿Qué tipo de música te gustaría explorar?',
            'ejemplos': 'Puedes pedir por género, artista, época o estado de ánimo',
            'placeholder': 'Pide recomendaciones musicales...',
            'tipo': 'recomendaciones_generales'
        },
        'artistas_info': {
            'pregunta': '🎤 ¿Sobre qué artista te gustaría saber?',
            'ejemplos': 'Ejemplos: "The Beatles", "Bad Bunny", "Taylor Swift", "Shakira"',
            'placeholder': 'Pregunta sobre un artista...',
            'tipo': 'artistas_info'
        },
        'discografias_info': {
            'pregunta': '💿 ¿De qué artista quieres conocer la discografía?',
            'ejemplos': 'Ejemplos: "Karol G", "Bad Bunny", "Taylor Swift", "The Beatles"',
            'placeholder': 'Pregunta por una discografía...',
            'tipo': 'discografias_info'
        },
        'generos_info': {
            'pregunta': '🎶 ¿Sobre qué género musical quieres información?',
            'ejemplos': 'Ejemplos: "rock", "reggaeton", "jazz", "salsa"',
            'placeholder': 'Pregunta sobre un género musical...',
            'tipo': 'generos_info'
        }
    }
    
    contexto = contextos.get(tipo)
    if not contexto:
        return jsonify({
            'success': False, 
            'error': 'Tipo de conversación no válido'
        })
    
    return jsonify({'success': True, **contexto})

@app.route('/recomendar', methods=['POST'])
def recomendar():
    """Genera recomendaciones específicas basadas en contexto"""
    if not agente_musical:
        return jsonify({
            'success': False,
            'error': 'El agente musical no está disponible en este momento.'
        })
    
    data = request.json
    tipo = data.get('tipo', '').strip()
    mensaje = data.get('mensaje', '').strip()
    
    if not tipo or not mensaje:
        return jsonify({
            'success': False,
            'error': 'Datos incompletos para la recomendación'
        })
    
    logger.info(f"🎵 Solicitando recomendación - Tipo: '{tipo}', Mensaje: '{mensaje}'")
    
    try:
        # Construir consulta según el tipo
        consultas_contexto = {
            'gustos': f"Recomiéndame música basada en estos gustos: {mensaje}. Proporciona 6-8 canciones específicas con artistas y una breve explicación de por qué recomiendas cada una.",
            'estado_animo': f"Recomiéndame música para este estado de ánimo: {mensaje}. Proporciona 6-8 canciones específicas con artistas y una breve explicación de cómo se relacionan con este estado emocional.",
            'ocasion': f"Recomiéndame música para esta ocasión: {mensaje}. Proporciona 6-8 canciones específicas con artistas y una breve explicación de por qué son adecuadas para esta situación."
        }
        
        consulta = consultas_contexto.get(tipo, f"Recomiéndame música sobre: {mensaje}. Proporciona 6-8 canciones específicas con artistas y una breve explicación.")
        
        # Usar el agente para procesar la recomendación
        resultado = agente_musical.procesar_consulta(consulta)
        
        if resultado['success']:
            # Formatear la respuesta como recomendaciones estructuradas
            recomendaciones = [{
                'cancion': 'Consulta procesada',
                'artista': 'Sistema',
                'explicacion': resultado['respuesta']
            }]
            
            return jsonify({
                'success': True,
                'recomendaciones': recomendaciones,
                'proveedor': resultado['proveedor']
            })
        else:
            return jsonify({
                'success': False,
                'error': resultado['error']
            })
            
    except Exception as e:
        logger.error(f"❌ Error generando recomendación: {e}")
        return jsonify({
            'success': False,
            'error': f'Error generando recomendaciones: {str(e)}'
        })

@app.route('/historial', methods=['GET'])
def obtener_historial():
    if not agente_musical:
        return jsonify({
            'success': False,
            'error': 'Agente no disponible',
            'historial': []
        })
    
    try:
        historial_completo = agente_musical.obtener_historial()
        
        # Formatear el historial para el frontend
        historial_formateado = []
        
        for item in historial_completo[-5:]:  # Últimos 5 elementos
            # Extraer información relevante para mostrar en el historial
            consulta = item.get('consulta', '')
            respuesta = item.get('respuesta', '')
            
            # Crear un resumen de la consulta
            if len(consulta) > 30:
                consulta_resumen = consulta[:30] + "..."
            else:
                consulta_resumen = consulta
            
            # Determinar el tipo basado en el contenido
            if any(palabra in consulta.lower() for palabra in ['recomienda', 'música para', 'canciones para']):
                tipo = 'recomendacion'
            elif any(palabra in consulta.lower() for palabra in ['discografía', 'álbum', 'álbumes']):
                tipo = 'discografia'
            elif any(palabra in consulta.lower() for palabra in ['quién es', 'información de', 'artista']):
                tipo = 'artista'
            else:
                tipo = 'consulta'
            
            historial_formateado.append({
                'consulta': consulta,
                'consulta_resumen': consulta_resumen,
                'tipo': tipo,
                'timestamp': item.get('timestamp', len(historial_formateado))
            })
        
        return jsonify({
            'success': True,
            'historial': historial_formateado
        })
        
    except Exception as e:
        logger.error(f"❌ Error obteniendo historial: {e}")
        return jsonify({
            'success': False,
            'error': f'Error obteniendo historial: {str(e)}',
            'historial': []
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)