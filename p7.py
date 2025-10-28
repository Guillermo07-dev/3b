from pathlib import Path

def ejercicio_7_crear_y_eliminar_carpeta(nombre_carpeta="carpeta_prueba"):
    ruta = Path(nombre_carpeta)
    ruta.mkdir(exist_ok=True)
    # crear un archivo ejemplo adentro
    ejemplo = ruta / "archivo_ejemplo.txt"
    ejemplo.write_text("contenido", encoding="utf-8")
    print(f"[7] Carpeta y archivo creados: {ruta.resolve()} / {ejemplo.name}")

    # La eliminación de la carpeta fallará ya que contiene archivos adentro.

    try:
        ruta.rmdir()
        print(f"[7] Carpeta eliminada (estaba vacía).")
    except OSError as e:
        print(f"[7] No se puede eliminar la carpeta porque no está vacía: {e}")

ejercicio_7_crear_y_eliminar_carpeta()