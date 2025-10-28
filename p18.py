from PyQt6 import QtWidgets, QtCore, QtGui
from temporizador_ui import Ui_Form  # Cambiá según cómo se llame la clase en tu .ui
import sys

class Temporizador(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.actualizar_tiempo)

        self.ui.btnIniciar.clicked.connect(self.iniciar_temporizador)

        self.tiempo_restante = 0  # en segundos
        self.parpadeo = False

    def iniciar_temporizador(self):
        minutos = self.ui.spinMinutos.value()
        self.tiempo_restante = minutos * 60  # convertir a segundos
        self.timer.start(1000)  # cada 1 segundo
        self.ui.labelTiempo.setStyleSheet("color: black; font-size: 30px;")
        self.actualizar_tiempo()

    def actualizar_tiempo(self):
        if self.tiempo_restante > 0:
            self.tiempo_restante -= 1
            minutos = self.tiempo_restante // 60
            segundos = self.tiempo_restante % 60
            self.ui.labelTiempo.setText(f"{minutos:02d}:{segundos:02d}")
        else:
            self.timer.stop()
            self.avisar()

    def avisar(self):
        # Cambiar color y hacer parpadear
        self.ui.labelTiempo.setStyleSheet("color: red; font-size: 30px;")
        self.ui.labelTiempo.setText("¡Tiempo cumplido!")

        # Parpadeo simple
        self.animacion = QtCore.QTimer()
        self.animacion.timeout.connect(self.parpadear)
        self.animacion.start(500)

        # Mostrar mensaje emergente
        QtWidgets.QMessageBox.information(self, "Aviso", "El tiempo de cocción ha finalizado.")

        # (Opcional) Reproducir sonido si tenés uno
        # import os
        # os.system("start sonido.wav")  # en Windows

    def parpadear(self):
        self.parpadeo = not self.parpadeo
        if self.parpadeo:
            self.ui.labelTiempo.hide()
        else:
            self.ui.labelTiempo.show()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ventana = Temporizador()
    ventana.setWindowTitle("Temporizador de Horno")
    ventana.show()
    sys.exit(app.exec())
