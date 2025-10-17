import requests
import json

class PlanificadorRutas:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://graphhopper.com/api/1/route"
    
    def obtener_ruta(self, origen, destino):
        params = {
            'key': self.api_key,
            'point': [origen, destino],
            'vehicle': 'car',
            'locale': 'es',
            'instructions': True,
            'calc_points': True
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Error en la API: {response.status_code}")
                print(f"Mensaje: {response.text}")
                return None
        except Exception as e:
            print(f"Error de conexion: {e}")
            return None
    
    def formatear_tiempo(self, segundos):
        horas = int(segundos // 3600)
        minutos = int((segundos % 3600) // 60)
        if horas > 0:
            return f"{horas}h {minutos:02d}min"
        else:
            return f"{minutos}min"
    
    def formatear_distancia(self, metros):
        return f"{(metros / 1000):.2f} km"
    
    def mostrar_instrucciones(self, datos_ruta):
        if not datos_ruta or 'paths' not in datos_ruta:
            print("No se pudieron obtener las instrucciones de la ruta.")
            return
        
        ruta = datos_ruta['paths'][0]
        
        print(f"RESUMEN DE LA RUTA")
        print(f"Distancia total: {self.formatear_distancia(ruta['distance'])}")
        print(f"Tiempo estimado: {self.formatear_tiempo(ruta['time'] / 1000)}")
        
        print(f"INSTRUCCIONES DETALLADAS:")
        
        if 'instructions' in ruta:
            for i, instruccion in enumerate(ruta['instructions'], 1):
                distancia = self.formatear_distancia(instruccion['distance'])
                texto = instruccion.get('text', 'Continuar')
                print(f"{i:2d}. {texto} ({distancia})")
        else:
            print("No hay instrucciones detalladas disponibles.")
    
    def ejecutar(self):
        print("=" * 60)
        print("PLANIFICADOR DE RUTAS - BIBLIOTECA NACIONAL")
        print("Desarrollado por: Manuel Arrue")
        print("RUT: 21.757.922-8")
        print("=" * 60)
        
        while True:
            print("Ingrese las ubicaciones para calcular la ruta")
            print("Escriba 's' o 'salir' para terminar el programa")
            
            origen = input("Ubicacion de origen: ").strip()
            if origen.lower() in ['s', 'salir']:
                print("Hasta luego! Gracias por usar el planificador.")
                break
            
            destino = input("Ubicacion de destino: ").strip()
            if destino.lower() in ['s', 'salir']:
                print("Hasta luego! Gracias por usar el planificador.")
                break
            
            print("Calculando la mejor ruta...")
            
            datos_ruta = self.obtener_ruta(origen, destino)
            
            if datos_ruta:
                self.mostrar_instrucciones(datos_ruta)
            else:
                print("No se pudo calcular la ruta. Verifique las ubicaciones.")
            
            print("-" * 50)
            input("Presione Enter para continuar...")

API_KEY = "81361e73-e909-4160-99d3-7f861086cb3a"

if __name__ == "__main__":
    planificador = PlanificadorRutas(API_KEY)
    planificador.ejecutar()