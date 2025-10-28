import json
from pathlib import Path

def ejercicio_5_abrir_json_para_escritura():
    ruta = Path("notas_materias.json")
    # Ejemplo: actualizar una nota
    with ruta.open("r+", encoding="utf-8") as f:
        data = json.load(f)
        data["materias"].append({"nombre": "Inglés", "nota": 6})
        f.seek(0)
        f.truncate()
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"[5] JSON abierto y modificado (se agregó Inglés)")

    # Llamada a la función
ejercicio_5_abrir_json_para_escritura()
