from litellm import completion
from config.settings import Config

class WebCorrector:
    def __init__(self, api_key):
        self.api_key = api_key

    def analizar_y_corregir(self, contenido_archivo):
        prompt = f"Actúa como experto web. Corrige y mejora este código HTML/PHP. Devuelve SOLO el código corregido:\n{contenido_archivo}"
        
        response = completion(
            model=Config.MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            api_key=self.api_key
        )
        return response.choices[0].message.content