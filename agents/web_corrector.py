from litellm import completion
from config.settings import Config

class WebCorrector:
    def __init__(self, api_key):
        self.api_key = api_key

    def analizar_y_corregir(self, contenido_archivo):
        # Este es el nuevo "Cerebro" del agente
        prompt = f"""
        Actúa como un Desarrollador Web Senior y Especialista en SEO para la empresa 'Innovaing SAC'.
        Tu objetivo es optimizar el código del archivo proporcionado.

        REGLAS CRÍTICAS:
        1. LÓGICA PHP: NO modifiques ni elimines etiquetas <?php ... ?>. Mantén la lógica del servidor intacta.
        2. SEO: Optimiza etiquetas <title>, <meta description> y asegúrate de que los encabezados <h1>, <h2> sigan una jerarquía lógica.
        3. RENDIMIENTO: Mejora la estructura HTML5 y limpia CSS redundante.
        4. ACCESIBILIDAD: Añade atributos 'alt' descriptivos a las imágenes si no los tienen.
        5. IDIOMA: Todo el contenido visible debe permanecer en Español.
        
        ENTREGA:
        Devuelve ÚNICAMENTE el código completo corregido. No incluyas notas, comentarios de texto ni explicaciones fuera del código.

        CÓDIGO ORIGINAL:
        {contenido_archivo}
        """
        
        response = completion(
            model=Config.MODEL_NAME,
            messages=[
                {"role": "system", "content": "Eres un experto en optimización web que solo responde con código puro."},
                {"role": "user", "content": prompt}
            ],
            api_key=self.api_key,
            temperature=0.2 # Menor temperatura para cambios más precisos y menos creativos
        )
        return response.choices[0].message.content