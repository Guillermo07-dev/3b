# main.py
from PyQt6 import QtWidgets, QtGui, QtCore
from password_ui import Ui_Form
import sys
import random
import string

class PasswordGenerator(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.setWindowTitle("Generador de Contraseñas")

        # Conexiones
        self.ui.btnGenerate.clicked.connect(self.generar)
        self.ui.btnCopy.clicked.connect(self.copiar_portapapeles)
        self.ui.btnSave.clicked.connect(self.guardar_en_archivo)

    def generar(self):
        length = self.ui.spinLength.value()
        use_upper = self.ui.chkUpper.isChecked()
        use_lower = self.ui.chkLower.isChecked()
        use_digits = self.ui.chkDigits.isChecked()
        use_symbols = self.ui.chkSymbols.isChecked()

        caracteres = ""
        if use_upper:
            caracteres += string.ascii_uppercase
        if use_lower:
            caracteres += string.ascii_lowercase
        if use_digits:
            caracteres += string.digits
        if use_symbols:
            # símbolos seguros básicos
            caracteres += "!@#$%^&*()-_=+[]{};:,.<>?/"

        if not caracteres:
            QtWidgets.QMessageBox.warning(self, "Error", "Debes seleccionar al menos un tipo de carácter.")
            return

        # Asegurar que haya al menos un carácter de cada tipo seleccionado
        password_chars = []
        if use_upper:
            password_chars.append(random.choice(string.ascii_uppercase))
        if use_lower:
            password_chars.append(random.choice(string.ascii_lowercase))
        if use_digits:
            password_chars.append(random.choice(string.digits))
        if use_symbols:
            password_chars.append(random.choice("!@#$%^&*()-_=+[]{};:,.<>?/"))

        # completar la contraseña al tamaño pedido
        while len(password_chars) < length:
            password_chars.append(random.choice(caracteres))

        random.shuffle(password_chars)
        password = "".join(password_chars[:length])

        self.ui.linePassword.setText(password)

    def copiar_portapapeles(self):
        texto = self.ui.linePassword.text()
        if not texto:
            QtWidgets.QMessageBox.information(self, "Copiar", "No hay contraseña para copiar.")
            return
        clipboard = QtWidgets.QApplication.clipboard()
        clipboard.setText(texto)
        QtWidgets.QMessageBox.information(self, "Copiar", "Contraseña copiada al portapapeles.")

    def guardar_en_archivo(self):
        texto = self.ui.linePassword.text()
        if not texto:
            QtWidgets.QMessageBox.information(self, "Guardar", "No hay contraseña para guardar.")
            return
        # guardamos en un archivo simple "contraseñas.txt" en modo append
        try:
            with open("contrasenas.txt", "a", encoding="utf-8") as f:
                f.write(texto + "\n")
            QtWidgets.QMessageBox.information(self, "Guardar", "Contraseña guardada en contrasenas.txt")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"No se pudo guardar: {e}")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ventana = PasswordGenerator()
    ventana.show()
    sys.exit(app.exec())
