import google.generativeai as genai
import re
import os
import logging
from typing import List, Dict
from dotenv import load_dotenv

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AgenteMusicalLLM:
    def __init__(self, api_key: str = None):
        load_dotenv()
        
        if api_key is None:
            api_key = os.getenv('GEMINI_API_KEY')
            
        if not api_key:
            raise ValueError("❌ No se encontró GEMINI_API_KEY en .env")
        
        # Configurar Gemini
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')
        self.historial = []
        
        logger.info("✅ Agente Musical LLM inicializado correctamente")

    def procesar_consulta(self, consulta: str) -> Dict:
        """Procesa cualquier consulta musical de forma conversacional usando LLM"""
        try:
            prompt = f"""
            Eres un asistente musical experto y conversacional. Responde de manera natural y útil.

            CONSULTA DEL USUARIO: "{consulta}"

            INSTRUCCIONES:
            - Responde en español de forma conversacional y amigable
            - Proporciona información musical completa y actualizada
            - Si preguntan sobre un artista: da biografía, género, éxitos, discografía relevante
            - Si preguntan sobre discografía/álbumes: lista los álbumes principales con años y éxitos
            - Si piden canciones: recomienda canciones específicas con explicaciones breves
            - Si es una pregunta general: responde con información completa y útil
            - Usa emojis apropiados para hacerlo más amigable 🎵
            - Sé detallado pero mantén un tono conversacional

            EJEMPLOS DE RESPUESTAS:

            Para "¿Quién es Bad Bunny?":
            "¡Bad Bunny es un superastro! 🐰 Es un cantante puertorriqueño de reggaeton y trap latino. 
            Empezó en 2016 y ahora es de los artistas más escuchados del mundo 🌍

            **Sus éxitos más famosos:** 
            • "Dákiti" - colaboración con Jhay Cortez
            • "Tití Me Preguntó" - de su álbum Un Verano Sin Ti  
            • "Yo Perreo Sola" - himno de empoderamiento

            **Discografía principal:**
            • 2022 - "Un Verano Sin Ti" (ganador del Grammy)
            • 2020 - "El Último Tour Del Mundo"
            • 2020 - "YHLQMDLG"
            • 2018 - "X 100pre" (su primer álbum)"

            Para "discografía de Taylor Swift":
            "¡La discografía de Taylor Swift es impresionante! 🎤 Ha pasado del country al pop y ahora está en su era 'Taylor's Version'. Aquí sus álbumes principales:

            **Álbumes de Estudio:**
            • 2023 - "1989 (Taylor's Version)" - Pop brillante con hits como "Shake It Off"
            • 2022 - "Midnights" - Pop synth con "Anti-Hero"
            • 2020 - "Folklore" y "Evermore" - eras indie/folk
            • 2019 - "Lover" - Pop romántico
            • 2017 - "Reputation" - Pop oscuro y personal

            **Dato curioso:** Está re-grabando todos sus álbumes anteriores para tener el control de su música 🎵"

            Para "álbum Un Verano Sin Ti de Bad Bunny":
            "¡'Un Verano Sin Ti' es EL álbum que dominó 2022! 🌊 Es una obra maestra del reggaeton que mezcla playa, romance y diversión.

            **Detalles del álbum:**
            • Año: 2022
            • Género: Reggaeton, Pop, Trap
            • Duración: 81 minutos (23 canciones)

            **Éxitos principales:**
            • "Tití Me Preguntó" - viral en TikTok
            • "Me Porto Bonito" - con Chencho Corleone  
            • "Ojitos Lindos" - con Bomba Estéreo
            • "Neverita" - sonido playero

            **Logros:** 
            • Grammy al Mejor Álbum de Música Urbana
            • 13 semanas en #1 del Billboard 200
            • Álbum más streamed del año en Spotify"

            Para "recomienda rock de los 80s":
            "¡Claro! El rock de los 80s es increíble 🎸 Aquí tienes mis recomendaciones:

            1. **"Sweet Child O' Mine" - Guns N' Roses** 
               El riff de guitarra más icónico de la historia 🤘

            2. **"Livin' on a Prayer" - Bon Jovi**
               Himno de arena rock que todos cantamos 🎤

            3. **"Every Breath You Take" - The Police**
               Rock new wave con un groove hipnótico 🎶

            4. **"Billie Jean" - Michael Jackson**  
               Aunque es pop, revolucionó la producción musical 👑

            ¿Te gusta alguno en particular? Puedo recomendarte más similares 😊"

            Responde de forma NATURAL, CONVERSACIONAL y ÚTIL. Usa emojis para hacerlo más amigable.
            """

            logger.info(f"🎵 Procesando consulta: '{consulta}'")
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=1000,
                )
            )
            
            respuesta = response.text.strip()
            
            # Guardar en historial
            self.historial.append({
                'consulta': consulta,
                'respuesta': respuesta,
                'timestamp': len(self.historial)
            })
            
            return {
                'success': True,
                'respuesta': respuesta,
                'tipo': 'conversacional',
                'proveedor': 'Gemini 2.0 Flash'
            }
            
        except Exception as e:
            logger.error(f"❌ Error procesando consulta: {e}")
            return {
                'success': False,
                'error': f"Lo siento, no pude procesar tu consulta en este momento. Error: {str(e)}",
                'tipo': 'error'
            }

    def obtener_historial(self) -> List[Dict]:
        """Obtiene el historial de conversaciones"""
        return self.historial

# Instancia global del agente
agente_musical = AgenteMusicalLLM()