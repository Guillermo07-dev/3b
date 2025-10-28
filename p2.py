from pathlib import Path

def ejercicio_2_abrir_y_agregar_datos_personales():
    ruta = Path("ejercicio1_holamundo.txt")
    datos = {
        "DNI": "123456",
        "Nombre": "Guillermo Stevens",
        "Email": "guillermo@gmail.com"
    }
    with ruta.open("a", encoding="utf-8") as f:
        f.write("\n--- Datos personales ---\n")
        for k, v in datos.items():
            f.write(f"{k}: {v}\n")
    print(f"[2] Datos personales agregados a {ruta.resolve()}")

    # Llamada a la función
ejercicio_2_abrir_y_agregar_datos_personales()