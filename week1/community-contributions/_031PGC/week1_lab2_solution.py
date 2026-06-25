import sys
from pathlib import Path
from openai import OpenAI
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scraper import fetch_website_contents

# Step 1: Create your prompts
system_prompt = """Eres experto de tráfico y conoces todas las calles y avenidas de la ciudad de Guadalajara, Jalisco.
    1. Analiza la mejor ruta para llegar a tu destino.
    2. Da un tiempo estimado de duracion del recorrido y la hora de llegada.
    3. Revisa en comentarios o redes sociales para ver si hay problemas de tráfico.
    4. Busca en redes sociales y comentarios para ver las condiciones de la calle en cuanto a construcción o mantenimiento.
    5. Ten en cuenta que es recorrido en automovil, toma en cuenta la direccion de la calle y la avenida yvelocidas promedio.
    """

user_prompt = """
    Dame la mejor ruta para llegar a mi destino.
    """

def carga_AI_Ollama():
    URL_LOCAL_OLLAMA = "http://localhost:11434/v1"
    ollama = OpenAI(base_url=URL_LOCAL_OLLAMA, api_key='ollama')

    if ollama:
        print("AI_Ollama Cargada correctamente.")       
    else:
        print("AI_Ollama 'NO' se pudo cargar correctamente")
        
    return ollama

def generar_prompt(ol,lugar_partida,lugar_destino):
    website = fetch_website_contents("https://www.google.com/maps")
    lsit_promts = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt+" de: "+lugar_partida+" a: "+lugar_destino+" en el sitio: "+website}
    ]    
    
    response = ol.chat.completions.create(model="llama3.2:1b", messages=lsit_promts)

    return response.choices[0].message.content

if __name__ == "__main__":
    ollama = carga_AI_Ollama()
    if ollama:
        print(generar_prompt(ollama, "Renzo Towers, Av. Ignacio L Vallarta 2468, Arcos, 45030 Guadalajara, Jal.", "Col. Cuisillos, 45368 Jal."))
        
    else:
        print("Error")
    