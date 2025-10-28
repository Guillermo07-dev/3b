import json
from pathlib import Path

def ejercicio_4_crear_json_materias_notas():
    data = {
        "materias": [
            {"nombre": "Programación", "nota": 10},
            {"nombre": "Matemática", "nota": 10},
            {"nombre": "Sistemas", "nota": 9}
        ]
    }
    ruta = Path("notas_materias.json")
    ruta.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[4] JSON creado: {ruta.resolve()}")

    # Llamada a la función
ejercicio_4_crear_json_materias_notas()
