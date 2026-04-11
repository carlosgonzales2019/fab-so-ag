import os
from config.settings import Config
from tools.file_manager import FileManager
from agents.web_corrector import WebCorrector

def run_automation():
    # 1. Inicializar componentes
    # Usamos la carpeta de prueba 'test_web' por seguridad inicial
    path_real = "/home/u332430659/domains/innovaingsac.com/public_html/innovaing"
    fm = FileManager(path_real)
    agente = WebCorrector(Config.GROQ_API_KEY)
    
    print(f"--- Iniciando Escaneo Real en: {path_real} ---")
    
    # 2. Listar archivos HTML
    archivos = fm.listar_archivos()
    
    for archivo_ruta in archivos:
        print(f"Analizando: {archivo_ruta}...")
        
        # Leer contenido
        contenido_original = fm.leer_archivo(archivo_ruta)
        
        # Seguridad: No corregir si ya tiene nuestra marca
        if "<!-- AI-Corrected -->" in contenido_original:
            print(f"Skipping: {archivo_ruta} ya fue corregido por la IA.")
            continue
        
        # 3. La IA analiza y corrige
        print(f"Enviando a IA...")
        nuevo_contenido = agente.analizar_y_corregir(contenido_original)
        
        # Añadir firma de seguridad para evitar bucles
        nuevo_contenido_con_firma = f"<!-- AI-Corrected -->\n{nuevo_contenido}"
        
        # 4. Guardar cambios
        resultado = fm.escribir_archivo(archivo_ruta, nuevo_contenido_con_firma)
        print(f"Resultado: {resultado}")

if __name__ == "__main__":
    run_automation()