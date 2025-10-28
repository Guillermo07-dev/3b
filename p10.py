import tkinter as tk

# Crear ventana principal
root = tk.Tk()
root.title("Mi Calculadora - hecho por Guillermo Stevens")  # ✅ cambio de nombre
root.geometry("320x400")  # ✅ cambio de tamaño

# Campo de texto (display)
display = tk.Entry(root, justify="right", font=("Arial", 18))
display.pack(fill="x", padx=6, pady=6)

# Frame para los botones
frame = tk.Frame(root)
frame.pack()

# Botones numéricos
botones = [
    ("7",0,0),("8",0,1),("9",0,2),
    ("4",1,0),("5",1,1),("6",1,2),
    ("1",2,0),("2",2,1),("3",2,2),
    ("0",3,0)
]

for (txt,r,c) in botones:
    b = tk.Button(frame, text=txt, width=6, height=2, font=("Arial",14))
    b.grid(row=r, column=c, padx=3, pady=3)
    b.config(fg="blue")  # ✅ cambio de color de los números
    b.config(command=lambda t=txt: display.insert("end", t))

# Iniciar ventana
root.mainloop()
