import tkinter as tk
from tkinter import ttk, messagebox  

def ejercicio_12_calculo_imc():
    """
    IMC = peso(kg) / (altura(m))^2
    Categorías (OMS, aproximadas):
      <18.5 Bajo peso
      18.5–24.9 Normal
      25–29.9 Sobrepeso
      >=30 Obesidad
    """
    
    def calcular():
        try:
            peso = float(entry_peso.get())
            altura = float(entry_alt.get())
        except:
            messagebox.showerror("Error","Ingrese números válidos")
            return
        imc = peso / (altura**2)
        if imc < 18.5:
            cat = "Bajo peso"
        elif imc < 25:
            cat = "Normal"
        elif imc < 30:
            cat = "Sobrepeso"
        else:
            cat = "Obesidad"
        messagebox.showinfo("Resultado", f"IMC: {imc:.2f}\nCategoría: {cat}")

    win = tk.Tk()
    win.title("Calculadora IMC - Enfermería")
    win.geometry("300x200")  # opcional, define tamaño
    tk.Label(win, text="Peso (kg):").pack()
    entry_peso = tk.Entry(win)
    entry_peso.pack()
    tk.Label(win, text="Altura (m):").pack()
    entry_alt = tk.Entry(win)
    entry_alt.pack()
    tk.Button(win, text="Calcular IMC", command=calcular).pack(pady=6)
    win.mainloop()


ejercicio_12_calculo_imc()

