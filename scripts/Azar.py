import requests
import random
import string
import time
import os

API_URL = "http://library.demo.local/api/v1/books"
API_KEY = "cisco|dTOQf91Vzlawi69PRUUdvNpnh_e7ttAXFZA0Jf3J6hoS"

HEADERS = {
    "Content-Type": "application/json",
    "x-api-key": API_KEY
}

def verificar_conexion():
    print("Verificando conectividad basica...")
    try:
        response = requests.get(API_URL, timeout=5)
        print(f"Servidor responde. Status: {response.status_code}")
        return True
    except requests.exceptions.ConnectionError:
        print(f"No se puede conectar a: {API_URL}")
        return False
    except Exception as e:
        print(f"Advertencia: {e}")
        return True

def probar_api_key():
    print("Probando API Key con solicitud POST...")
    libro_prueba = {
        "id": 999,
        "title": "Libro de Prueba - Manuel Arrue",
        "author": "Manuel Arrue", 
        "isbn": "1234567890123"
    }
    
    try:
        response = requests.post(API_URL, json=libro_prueba, headers=HEADERS, timeout=10)
        print(f"Prueba POST - Status: {response.status_code}")
        
        if response.status_code in [200, 201]:
            print("API Key CORRECTA - Libro de prueba agregado exitosamente")
            return True
        elif response.status_code == 409:
            print("API Key CORRECTA - El libro de prueba ya existe")
            return True
        else:
            print(f"Error en prueba: {response.text[:100]}")
            return False
            
    except Exception as e:
        print(f"Error de conexion: {e}")
        return False

def generar_libro_aleatorio(id_libro):
    palabras_titulo = ['Redes', 'Programacion', 'Seguridad', 'Cisco', 'Python', 
                      'DevNet', 'Certificacion', 'Avanzada', 'Fundamentos', 'Cloud',
                      'Automatizacion', 'DevOps', 'Contenedores', 'Kubernetes', 'AWS']
    nombres_autores = ['Carlos', 'Ana', 'Miguel', 'Laura', 'David', 'Elena', 'Pedro', 'Sofia']
    apellidos_autores = ['Gomez', 'Lopez', 'Martinez', 'Rodriguez', 'Perez', 'Garcia']
    
    titulo = f"{random.choice(palabras_titulo)} {random.choice(palabras_titulo)} {random.randint(1, 100)}"
    autor = f"{random.choice(nombres_autores)} {random.choice(apellidos_autores)}"
    isbn = ''.join(random.choices(string.digits, k=13))
    
    return {
        "id": id_libro,
        "title": titulo,
        "author": autor,
        "isbn": isbn
    }

def agregar_libros_aleatorios():
    print("INICIANDO AGREGADO DE 50 LIBROS ALEATORIOS")
    print("Desarrollado por: Manuel Arrue - RUT: 21.757.922-8")
    print("URL de destino:", API_URL)
    print("-" * 60)
    
    libros_exitosos = 0
    libros_fallidos = 0
    
    for i in range(50):
        libro = generar_libro_aleatorio(200 + i)
        
        try:
            response = requests.post(API_URL, json=libro, headers=HEADERS, timeout=10)
            
            if response.status_code in [200, 201]:
                print(f"Libro {i+1:2d} agregado: {libro['title']}")
                libros_exitosos += 1
            elif response.status_code == 409:
                print(f"Libro {i+1:2d}: ID {libro['id']} duplicado, intentando con nuevo ID...")
                libro['id'] = 300 + i
                response_retry = requests.post(API_URL, json=libro, headers=HEADERS, timeout=10)
                if response_retry.status_code in [200, 201]:
                    print(f"Libro {i+1:2d} agregado con ID {libro['id']}")
                    libros_exitosos += 1
                else:
                    print(f"Libro {i+1:2d} fallo incluso con nuevo ID")
                    libros_fallidos += 1
            else:
                print(f"Libro {i+1:2d}: Error HTTP {response.status_code}")
                libros_fallidos += 1
                
        except requests.exceptions.ConnectionError:
            print(f"Error conexion libro {i+1}: No se puede conectar al servidor")
            libros_fallidos += 1
            break
        except Exception as e:
            print(f"Error libro {i+1}: {e}")
            libros_fallidos += 1
        
        time.sleep(0.1)
    
    print(f"RESUMEN FINAL:")
    print(f"   Libros agregados exitosamente: {libros_exitosos}/50")
    print(f"   Libros fallidos: {libros_fallidos}/50")
    return libros_exitosos

def listar_libros_existentes():
    print("INTENTANDO LISTAR LIBROS EXISTENTES...")
    
    try:
        response = requests.get(API_URL, headers=HEADERS, timeout=10)
        if response.status_code == 200:
            libros = response.json()
            print(f"Total de libros en catalogo: {len(libros)}")
            print("-" * 60)
            
            libros_recientes = libros[-10:] if len(libros) > 10 else libros
            for i, libro in enumerate(libros_recientes, 1):
                titulo = libro.get('title', 'Sin titulo')
                autor = libro.get('author', 'Sin autor')
                print(f"{i:2d}. ID: {libro['id']:3} | {titulo[:35]:35} | {autor}")
            
            if len(libros) > 10:
                print(f"... y {len(libros) - 10} libros mas")
                
        else:
            print(f"No se pueden listar libros (HTTP {response.status_code})")
            
    except Exception as e:
        print(f"No se pueden listar libros: {e}")

def crear_evidencia(libros_agregados):
    try:
        evidencia_path = os.path.join(os.path.expanduser("~"), "evidencia_libros.txt")
        with open(evidencia_path, "w") as f:
            f.write(f"Evaluacion Parcial 2 - Manuel Arrue\n")
            f.write(f"Libros agregados exitosamente: {libros_agregados}/50\n")
            f.write(f"Fecha: {time.ctime()}\n")
        print(f"Archivo de evidencia creado: {evidencia_path}")
        return True
    except Exception as e:
        print(f"No se pudo crear archivo de evidencia: {e}")
        return False

if __name__ == "__main__":
    print("INICIANDO SCRIPT DE GESTION DE BIBLIOTECA")
    print("Manuel Arrue - RUT: 21.757.922-8")
    print("=" * 50)
    
    if verificar_conexion():
        if probar_api_key():
            print("=" * 50)
            print("PROCEDIENDO CON LA CARGA DE 50 LIBROS")
            print("=" * 50)
            
            libros_agregados = agregar_libros_aleatorios()
            
            listar_libros_existentes()
            
            print(f"PROCESO COMPLETADO")
            print(f"Se intentaron agregar 50 libros")
            print(f"Libros exitosos: {libros_agregados}")
            
            crear_evidencia(libros_agregados)
            
        else:
            print("LA API KEY NO FUNCIONA")
    else:
        print("NO HAY CONEXION AL SERVIDOR")