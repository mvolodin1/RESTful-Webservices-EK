from PyQt6.uic import *
from PyQt6.QtWidgets import *
import sys
import MyView
import MyModel


class MyController:

    def __init__(self):
        self.view = MyView.MyView(self)
        self.model = MyModel.MyModel()
        self.view.show()

    def submit(self) -> None:
        typ = self.view.getTyp()
        monat = self.view.getMonat()
        jahr = self.view.getJahr()
        result = self.model.formatiert(typ, monat, jahr)
        self.view.setAusgabe(result)
        self.view.setTxtStatusbar("Abfrage ok")

    def submitAdmin(self) -> None:
        typ = self.view.getAdminTyp()
        monat = self.view.getAdminMonat()
        anzahl = self.view.getAdminWert()
        aktion = self.view.getAdminAktion()
        status = self.model.datenSenden(typ, monat, anzahl, aktion)
        self.view.setTxtStatusbar(f"Status: {status}")
        alle = self.model.formatiertAlle()
        self.view.setAdminAusgabe(alle["bus"], alle["bim"], alle["ubahn"])

    def reset(self) -> None:
        self.view.reset()

    def resetAdmin(self) -> None:
        self.view.resetAdmin()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    c = MyController()
    sys.exit(app.exec())