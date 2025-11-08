import google.generativeai as genai
import os
from dotenv import load_dotenv

def detectar_modelos_disponibles():
    load_dotenv()
    api_key = os.getenv('GEMINI_API_KEY')
    
    if not api_key:
        print("❌ No hay GEMINI_API_KEY en .env")
        return
    
    genai.configure(api_key=api_key)
    
    print("🔍 Detectando modelos de Gemini disponibles...")
    print("=" * 50)
    
    try:
        # Listar todos los modelos disponibles
        models = genai.list_models()
        
        modelos_generativos = []
        for model in models:
            if 'generateContent' in model.supported_generation_methods:
                modelos_generativos.append(model.name)
                print(f"✅ {model.name}")
        
        print(f"\n📊 Total de modelos generativos: {len(modelos_generativos)}")
        
        if modelos_generativos:
            print("\n🎯 Modelos recomendados para usar:")
            for model in modelos_generativos[:3]:  # Mostrar primeros 3
                print(f"   gemini.configure(api_key=api_key)")
                print(f"   model = genai.GenerativeModel('{model.split('/')[-1]}')")
        
        return modelos_generativos
        
    except Exception as e:
        print(f"❌ Error al detectar modelos: {e}")
        return []

if __name__ == "__main__":
    detectar_modelos_disponibles()