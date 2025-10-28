from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox
import sys

def guardar_contacto():
    nombre = entrada_nombre.text().strip()
    contacto = entrada_contacto.text().strip()

    if not nombre or not contacto:
        QMessageBox.warning(ventana, "Error", "Por favor, completá ambos campos.")
        return

    with open("proveedores.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{nombre} - {contacto}\n")

    entrada_nombre.clear()
    entrada_contacto.clear()
    QMessageBox.information(ventana, "Guardado", "Contacto guardado correctamente.")

def mostrar_contactos():
    try:
        with open("proveedores.txt", "r", encoding="utf-8") as archivo:
            datos = archivo.read()
    except FileNotFoundError:
        datos = "No hay contactos guardados todavía."

    area_contactos.setPlainText(datos)

# Crear la app y la ventana
app = QApplication([])
ventana = QWidget()
ventana.setWindowTitle("Agenda de Proveedores")
ventana.resize(400, 300)

# Crear widgets
etiqueta_nombre = QLabel("Nombre:", ventana)
etiqueta_nombre.move(20, 20)

entrada_nombre = QLineEdit(ventana)
entrada_nombre.move(100, 20)
entrada_nombre.resize(250, 25)

etiqueta_contacto = QLabel("Contacto:", ventana)
etiqueta_contacto.move(20, 60)

entrada_contacto = QLineEdit(ventana)
entrada_contacto.move(100, 60)
entrada_contacto.resize(250, 25)

boton_guardar = QPushButton("Guardar", ventana)
boton_guardar.move(100, 100)
boton_guardar.clicked.connect(guardar_contacto)

boton_mostrar = QPushButton("Mostrar todos", ventana)
boton_mostrar.move(200, 100)
boton_mostrar.clicked.connect(mostrar_contactos)

area_contactos = QTextEdit(ventana)
area_contactos.move(20, 140)
area_contactos.resize(360, 130)
area_contactos.setReadOnly(True)

# Mostrar ventana
ventana.show()
sys.exit(app.exec())
