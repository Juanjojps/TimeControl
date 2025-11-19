from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from DI_U04_A04_01 import CronometroUI   # IMPORTANTE

app = QApplication([])

loader = QUiLoader()
loader.registerCustomWidget(CronometroUI)  # REGISTRO IMPORTANTE

file = QFile("mi_cronometro.ui")
file.open(QFile.ReadOnly)
window = loader.load(file)
file.close()

window.show()
app.exec()