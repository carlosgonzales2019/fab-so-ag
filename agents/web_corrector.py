from litellm import completion
import os

class WebCorrector:
    def __init__(self, api_key):
        self.api_key = api_key

    def analizar_y_corregir(self, contenido_archivo):
        prompt = f"""
        Actúa como un experto desarrollador web senior. 
        Analiza el siguiente código y devuelve ÚNICAMENTE el código corregido.
        Mejora el SEO, corrige errores de sintaxis y asegúrate de que sea moderno.
        Código:
        {contenido_archivo}
        """
        response = completion(
            model="groq/llama3-70b-8192",
            messages=[{"role": "user", "content": prompt}],
            api_key=self.api_key
        )
        return response.choices[0].message.content