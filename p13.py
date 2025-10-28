import tkinter as tk
from datetime import datetime  

def ejercicio_13_reloj_digital():
    win = tk.Tk()
    win.title("Reloj Digital")
    lbl = tk.Label(win, font=("Arial", 40))
    lbl.pack(padx=20, pady=20)

    def actualizar():
        ahora = datetime.now().strftime("%H:%M:%S")
        lbl.config(text=ahora)
        lbl.after(500, actualizar)  

    actualizar()
    win.mainloop()


ejercicio_13_reloj_digital()
