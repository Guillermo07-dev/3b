from pathlib import Path

def ejercicio_1_crear_txt_y_escribir():
    ruta = Path("ejercicio1_holamundo.txt")
    with ruta.open("w", encoding="utf-8") as f:
        f.write("Hola mundo\n")
    print(f"[1] Archivo creado: {ruta.resolve()} (contenido: 'Hola mundo')")

# Llamada a la función
ejercicio_1_crear_txt_y_escribir()

