from PyQt6.uic import *
from PyQt6.QtWidgets import *
import sys


class MyView(QMainWindow):

    def __init__(self, c):
        super().__init__()
        loadUi("Gui.ui", self)

        # Tab 1: Mitarbeiterübersicht
        self.pushButton.clicked.connect(c.submit)
        self.pushButton_2.clicked.connect(c.reset)
        self.pushButton_3.clicked.connect(self.close)

        # Tab 2: Admin-Dashboard
        self.pushButton_4.clicked.connect(c.submitAdmin)
        self.pushButton_5.clicked.connect(c.resetAdmin)
        self.pushButton_6.clicked.connect(self.close)

        self.reset()
        self.resetAdmin()

    # === Tab 1: Getter ===

    def getTyp(self) -> str:
        return self.comboBox.currentText()

    def getMonat(self) -> int:
        return self.spinBox.value()

    def getJahr(self) -> bool:
        return self.checkBox.isChecked()

    # === Tab 1: Setter ===

    def setAusgabe(self, html: str) -> None:
        self.textEdit.setHtml(html)

    def setTxtStatusbar(self, s: str) -> None:
        self.statusbar.showMessage(s)

    # === Tab 2: Getter ===

    def getAdminTyp(self) -> str:
        return self.comboBox_2.currentText()

    def getAdminMonat(self) -> int:
        return self.spinBox_2.value()

    def getAdminWert(self) -> int:
        return self.spinBox_3.value()

    def getAdminAktion(self) -> str:
        return self.comboBox_3.currentText()

    # === Tab 2: Setter ===

    def setAdminAusgabe(self, bus: str, tram: str, ubahn: str) -> None:
        self.textEdit_2.setHtml(bus)
        self.textEdit_3.setHtml(tram)
        self.textEdit_4.setHtml(ubahn)

    # === Resets ===

    def reset(self) -> None:
        self.textEdit.setHtml("")
        self.statusbar.showMessage("Noch keine Abfragen durchgeführt")
        self.comboBox.setCurrentIndex(0)
        self.spinBox.setValue(1)
        self.checkBox.setChecked(False)

    def resetAdmin(self) -> None:
        self.comboBox_2.setCurrentText("bus")
        self.spinBox_2.setValue(1)
        self.spinBox_3.setValue(0)
        self.comboBox_3.setCurrentText("PUT")
        self.textEdit_2.setHtml("")
        self.textEdit_3.setHtml("")
        self.textEdit_4.setHtml("")