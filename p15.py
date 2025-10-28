from PyQt6 import QtWidgets

def ejercicio_15_pyqt_ejemplo():
    app = QtWidgets.QApplication([])

    win = QtWidgets.QWidget()
    win.setWindowTitle("PyQt - Ventana modificada")
    win.resize(400, 200)

    btn = QtWidgets.QPushButton("Botón color", win)
    btn.setStyleSheet("background-color: lightgreen; font-size: 16px; border-radius: 8px;")
    btn.move(120, 70)

    win.show()
    app.exec()

ejercicio_15_pyqt_ejemplo()
