from PyQt6 import QtWidgets
from saludo_ui import Ui_Form  

class SaludoApp(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # Conectar botón
        self.ui.btnSaludar.clicked.connect(self.mostrar_saludo)

    def mostrar_saludo(self):
        print("Hola soy Guillermo")
    

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    ventana = SaludoApp()
    ventana.show()
    sys.exit(app.exec())

