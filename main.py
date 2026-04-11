import os
import time # <--- IMPORTANTE: Añadimos esto
from config.settings import Config
from tools.file_manager import FileManager
from agents.web_corrector import WebCorrector

def run_automation():
    path_real = "/home/u332430659/domains/innovaingsac.com/public_html/innovaing"
    fm = FileManager(path_real)
    agente = WebCorrector(Config.GROQ_API_KEY)
    
    print(f"--- Iniciando Escaneo Real en: {path_real} ---")
    
    archivos = fm.listar_archivos()
    
    for archivo_ruta in archivos:
        # LEER CONTENIDO PRIMERO PARA VERIFICAR MARCA
        contenido_original = fm.leer_archivo(archivo_ruta)
        
        # SEGURIDAD: Evitar bucle infinito y ahorro de tokens
        if "<!-- AI-Corrected -->" in contenido_original:
            print(f"Saltando: {archivo_ruta} (Ya corregido)")
            continue
            
        print(f"Analizando: {archivo_ruta}...")
        print(f"Enviando a IA...")
        
        try:
            nuevo_contenido = agente.analizar_y_corregir(contenido_original)
            nuevo_contenido_con_firma = f"<!-- AI-Corrected -->\n{nuevo_contenido}"
            resultado = fm.escribir_archivo(archivo_ruta, nuevo_contenido_con_firma)
            print(f"Resultado: {resultado}")
            
            # PAUSA DE SEGURIDAD para no saturar la API gratuita
            print("Esperando 15 segundos para evitar límites de velocidad...")
            time.sleep(15) 
            
        except Exception as e:
            print(f"Error en {archivo_ruta}: {e}")
            print("Esperando 30 segundos antes de reintentar el siguiente...")
            time.sleep(30)

if __name__ == "__main__":
    run_automation()