from agente_musical_conversacional import RecomendadorMusicaGeminiFinal, mostrar_recomendaciones
import os
from dotenv import load_dotenv

def main():
    print("🎵 AGENTE RECOMENDADOR CON IA - VERSIÓN FINAL")
    print("==============================================")
    print("💡 Usando Gemini 2.0 Flash - Rápido y Gratuito")
    print("🎓 Proyecto Educativo - Con IA Real")
    print("🛡️  Sistema de respaldo automático")
    print()
    
    try:
        # Inicializar Gemini
        agente = RecomendadorMusicaGeminiFinal()
        print("✅ ¡Sistema listo! Gemini 2.0 Flash activado")
        print("🎸 Puedes pedir recomendaciones de cualquier género")
        print("🌟 ¡Ahora con IA real funcionando!")
        print()
        
    except Exception as e:
        print(f"❌ Error de configuración: {e}")
        print("💡 Asegúrate de tener GEMINI_API_KEY en el archivo .env")
        return
    
    while True:
        print("=" * 50)
        print("📋 MENÚ PRINCIPAL - GEMINI 2.0 FLASH")
        print("=" * 50)
        print("1. 🎸 Recomendaciones por gustos musicales")
        print("2. 😊 Recomendaciones por estado de ánimo")
        print("3. 🎉 Recomendaciones para ocasión específica")
        print("4. 📚 Ver mi historial de consultas")
        print("5. 🔧 Información del sistema")
        print("6. ❌ Salir")
        print("-" * 50)
        
        opcion = input("\n👉 ¿Qué te gustaría hacer? (1-6): ").strip()
        
        if opcion == "1":
            print("\n🎤 Ejemplos: 'rock de los 80s', 'reggaeton y salsa', 'jazz clásico'")
            print("💡 Puedes ser específico con artistas, épocas o países")
            preferencias = input("🎵 Describe tus gustos musicales: ")
            if preferencias:
                resultado = agente.generar_recomendacion_contextual(preferencias, 6)
                mostrar_recomendaciones(resultado, "🎵 TUS RECOMENDACIONES CON IA")
            else:
                print("❌ Por favor, describe tus gustos musicales")
        
        elif opcion == "2":
            print("\n😊 Ejemplos: 'feliz', 'triste', 'energico', 'relajado', 'nostalgico'")
            estado = input("¿Cómo te sientes hoy? ")
            if estado:
                resultado = agente.analizar_estado_animo(estado, 5)
                mostrar_recomendaciones(resultado, f"😊 MÚSICA PARA CUANDO TE SIENTES {estado.upper()}")
            else:
                print("❌ Por favor, describe tu estado de ánimo")
        
        elif opcion == "3":
            print("\n🎉 Ejemplos: 'fiesta', 'estudio', 'ejercicio', 'viaje', 'cena romántica'")
            ocasion = input("¿Para qué ocasión necesitas música? ")
            if ocasion:
                resultado = agente.recomendar_por_ocasion(ocasion, 6)
                mostrar_recomendaciones(resultado, f"🎉 MÚSICA PARA {ocasion.upper()}")
            else:
                print("❌ Por favor, describe la ocasión")
        
        elif opcion == "4":
            historial = agente.obtener_historial()
            if historial:
                print("\n📚 TU HISTORIAL DE CONSULTAS CON IA")
                print("=" * 50)
                for i, rec in enumerate(historial, 1):
                    if 'preferencias' in rec:
                        print(f"{i}. 🎸 {rec['preferencias'][:50]}...")
                    elif 'estado_animo' in rec:
                        print(f"{i}. 😊 {rec['estado_animo'][:50]}...")
                    elif 'ocasion' in rec:
                        print(f"{i}. 🎉 {rec['ocasion'][:50]}...")
                    print(f"   🔧 {rec.get('proveedor', 'Gemini 2.0 Flash')}")
                    print(f"   📻 {len(rec['canciones'])} canciones recomendadas")
                    print()
            else:
                print("\n📝 Aún no tienes consultas en tu historial")
                print("💡 ¡Prueba alguna de las opciones anteriores!")
        
        elif opcion == "5":
            print("\n🔍 INFORMACIÓN DEL SISTEMA")
            print("=" * 40)
            print("🎵 AGENTE RECOMENDADOR MUSICAL CON IA")
            print("🎓 Proyecto Educativo - Versión Final")
            print("🔧 Tecnología: Google Gemini 2.0 Flash")
            print("💰 Costo: COMPLETAMENTE GRATIS")
            print("⚡ Velocidad: Respuestas rápidas")
            print("🛡️  Característica: Respaldo automático")
            print("🌐 IA Real: Recomendaciones inteligentes")
            print("\n✨ ¡Sistema educativo con IA funcional!")
        
        elif opcion == "6":
            print("\n🎓 ¡Gracias por usar el recomendador con IA!")
            print("¡Éxito en tu proyecto educativo! 🚀")
            break
        
        else:
            print("❌ Opción no válida. Por favor elige del 1 al 6")

if __name__ == "__main__":
    main()