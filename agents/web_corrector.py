from litellm import completion
import os

class WebCorrector:
    def __init__(self, api_key):
        self.api_key = api_key

    def analizar_y_corregir(self, contenido_archivo):
        prompt = f"Actúa como experto web senior. Corrige y mejora este código (HTML/CSS/JS/PHP). Mantén la lógica PHP intacta pero mejora el SEO y la estructura. Devuelve SOLO el código corregido:\n{contenido_archivo}"
        response = completion(
            model="groq/llama3-70b-8192",
            messages=[{"role": "user", "content": prompt}],
            api_key=self.api_key
        )
        return response.choices[0].message.content