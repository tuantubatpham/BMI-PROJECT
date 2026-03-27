from PyQt6.QtWidgets import QApplication, QMainWindow

from machine_trans.MainWindowExt import MainWindowExt

app=QApplication([])
qmain=QMainWindow()
my_window=MainWindowExt()
my_window.setupUi(qmain)
my_window.showWindow()
app.exec()
