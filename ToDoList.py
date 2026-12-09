from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox

class Clase(QtWidgets.QMainWindow):
    
    def __init__(self):
        super().__init__()
        
        uic.loadUi("ToDoList.ui", self)
        self.btnAgregar.clicked.connect(self.agregarTarea)
        self.btnEliminar.clicked.connect(self.eliminarTarea)
        self.btnActualizar.clicked.connect(self.actualizarTarea)

        self.editando= None

    def agregarTarea(self):
        tarea = self.editTarea.text().strip()
        
        if not tarea:
            QMessageBox.information(self, "Alerta", "La tarea esta vacia no es posible agregar un elemento vacio")
        else:
            self.lstTareas.addItem(tarea)

        self.editTarea.clear()
        self.editTarea.setFocus()
        #TODO AGREGAR VALIDACION DE CAMPO NO VACIÓ

    def eliminarTarea(self):
        indice = self.lstTareas.currentRow()
        #Como que no come verduras?
        if indice == -1:
            QMessageBox.information(self, "Alerta", "No se ah seleccionado ninguna tarea para borrar")
        else:
            self.lstTareas.takeItem(indice)

    def actualizarTarea(self):

        if self.editando is None:
            tareaIndice = self.lstTareas.currentRow()
            if tareaIndice == -1:
                QMessageBox.information(self, "Alerta", "No  se selecciono ninguna tarea")
                return

            self.editando = tareaIndice
            self.editTarea.setText(self.lstTareas.item(tareaIndice).text())
            self.editTarea.setFocus()   
            self.modoEditando(True)

        else:
            tareaActu = self.editTarea.text().strip()
            if not tareaActu:
                QMessageBox.information(self, "Alerta", "La tarea no puede quedar vacia")
                return

            self.lstTareas.item(self.editando).setText(tareaActu)
            self.editando = None
            self.editTarea.clear()
    
            self.modoEditando(False)

    def modoEditando(self, activo):
        self.btnAgregar.setEnabled(not activo)
        self.btnEliminar.setEnabled(not activo)
        self.lstTareas.setEnabled(not activo)

        if activo:
            self.btnAgregar.setText("Desactivado")
            self.btnEliminar.setText("Desactivado")
        else:
            self.btnAgregar.setText("Agregar")
            self.btnEliminar.setText("Eliminar")

"""
Esto es lo que investigue:

Método	                Devuelve	

currentItem()	        QListWidgetItem o None	
currentItem().text()	str
currentRow()	        int (-1 si no hay)	
currentItem().setText()	Cambia el texto del item actual

"""