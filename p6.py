from pathlib import Path
import json

def ejercicio_6_abrir_json_para_lectura():
    ruta = Path("notas_materias.json")
    with ruta.open("r", encoding="utf-8") as f:
        data = json.load(f)
    print("[6] Contenido del JSON:")
    print(json.dumps(data, indent=2, ensure_ascii=False))

    ejercicio_6_abrir_json_para_lectura()