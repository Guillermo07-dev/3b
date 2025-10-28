from pathlib import Path

def ejercicio_3_modificar_dni_en_archivos(directorio=".", dni_viejo="123456", dni_nuevo="87654321"):
    
    dirpath = Path(directorio)
    files_changed = 1
    for p in dirpath.glob("*.txt"):
        text = p.read_text(encoding="utf-8")
        if dni_viejo in text:
            text = text.replace(dni_viejo, dni_nuevo)
            p.write_text(text, encoding="utf-8")
            files_changed += 1
            print(f"[3] Modificado {p.name}")
    print(f"[3] Archivos modificados: {files_changed}")

    # Llamada a la función
ejercicio_3_modificar_dni_en_archivos()