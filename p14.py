import tkinter as tk
import string
import random

def ejercicio_14_generador_contrasenas():
   
    def generar(longitud=12, use_upper=True, use_digits=True, use_punct=True):
        chars = string.ascii_lowercase
        if use_upper:
            chars += string.ascii_uppercase
        if use_digits:
            chars += string.digits
        if use_punct:
            chars += "!@#$%&*"
        return ''.join(random.choice(chars) for _ in range(longitud))

    def on_generar():
        try:
            L = int(sp_long.get())
        except:
            L = 12
        pwd = generar(L, var_upper.get(), var_digits.get(), var_punct.get())
        entry_pwd.delete(0, "end")
        entry_pwd.insert(0, pwd)

    win = tk.Tk()
    win.title("Generador de contraseñas")
    win.geometry("300x250")

    tk.Label(win, text="Longitud:").pack()
    sp_long = tk.Spinbox(win, from_=6, to=32)
    sp_long.pack()

    var_upper = tk.BooleanVar(value=True)
    var_digits = tk.BooleanVar(value=True)
    var_punct = tk.BooleanVar(value=True)

    # ✅ usar 'variable=' en lugar de 'var='
    tk.Checkbutton(win, text="Mayúsculas", variable=var_upper).pack(anchor="w")
    tk.Checkbutton(win, text="Dígitos", variable=var_digits).pack(anchor="w")
    tk.Checkbutton(win, text="Puntuación", variable=var_punct).pack(anchor="w")

    tk.Button(win, text="Generar", command=on_generar).pack(pady=6)
    entry_pwd = tk.Entry(win, width=40)
    entry_pwd.pack(pady=6)

    win.mainloop()


ejercicio_14_generador_contrasenas()
