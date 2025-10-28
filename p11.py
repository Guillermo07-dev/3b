import tkinter as tk
from tkinter import ttk, messagebox  

def convertir():
    try:
        v = float(entry_val.get())
    except:
        messagebox.showerror("Error", "Ingrese un número válido")
        return

    opcion = combo.get()
    if opcion == "cm a m":
        resultado = v / 100
    elif opcion == "ha a m2":
        resultado = v * 10000
    elif opcion == "°C a °F":
        resultado = (v * 9 / 5) + 32
    elif opcion == "km a ha":
        # Kilómetros a Hectáreas
        resultado = v * 100
    else:
        resultado = "Opción inválida"

    lbl_res.config(text=f"Resultado: {resultado}")

# --- Interfaz ---
win = tk.Tk()
win.title("Conversor simple")
win.geometry("300x200")  

tk.Label(win, text="Valor:").pack()
entry_val = tk.Entry(win)
entry_val.pack()

combo = ttk.Combobox(win,
    values=["cm a m", "ha a m2", "°C a °F", "km^2 a ha"],
    state="readonly"
)
combo.current(0)
combo.pack(pady=6)

tk.Button(win, text="Convertir", command=convertir).pack(pady=6)

lbl_res = tk.Label(win, text="Resultado: ")
lbl_res.pack(pady=6)

win.mainloop()
