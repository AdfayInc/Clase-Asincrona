import sys
from PyQt5.QtWidgets import QApplication
from ToDoList import Clase

app = QApplication(sys.argv)

ventana = Clase()
ventana.show()

sys.exit(app.exec_())