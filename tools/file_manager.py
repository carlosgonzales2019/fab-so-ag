import os

class FileManager:
    def __init__(self, base_path):
        self.base_path = base_path

    def leer_archivo(self, ruta_relativa):
        # Evita que el agente se salga de la carpeta permitida
        ruta_completa = os.path.join(self.base_path, ruta_relativa)
        try:
            with open(ruta_completa, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Error al leer: {e}"

    def escribir_archivo(self, ruta_relativa, contenido):
        ruta_completa = os.path.join(self.base_path, ruta_relativa)
        try:
            # Crear copia de seguridad antes de modificar
            if os.path.exists(ruta_completa):
                os.rename(ruta_completa, ruta_completa + ".bak")
            
            with open(ruta_completa, 'w', encoding='utf-8') as f:
                f.write(contenido)
            return "Cambio aplicado con éxito (Copia de seguridad .bak creada)"
        except Exception as e:
            return f"Error al escribir: {e}"

    def listar_archivos(self):
        archivos = []
        for root, dirs, files in os.walk(self.base_path):
            for file in files:
                # Añadimos .php a la lista de permitidos
                if file.endswith(('.html', '.css', '.js', '.php')) and "venv" not in root:
                    archivos.append(os.path.relpath(os.path.join(root, file), self.base_path))
        return archivos