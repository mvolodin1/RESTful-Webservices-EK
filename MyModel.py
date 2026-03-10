import requests

MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni",
          "Juli", "August", "September", "Oktober", "November", "Dezember"]


class MyModel:

    def __init__(self):
        self.url = "http://127.0.0.1:5000"
        self.bekommen = None

    def datenBekommen(self, typ, monat, jahr) -> None:
        """Holt Mitarbeiterdaten vom Webservice und speichert sie in self.bekommen.
        """
        urlJetzt = f"{self.url}/verkehrsmittel/{typ}"
        params = {"monat": monat} if not jahr else {}
        try:
            response = requests.get(urlJetzt, params=params)
            response.raise_for_status()
            self.bekommen = response.json()
        except requests.HTTPError as e:
            self.bekommen = None
            print(f"HTTP-Fehler: {e.response.status_code}")
        except requests.exceptions.ConnectionError:
            self.bekommen = None
            print("Server läuft nicht!")

    def datenSenden(self, typ, monat, anzahl, aktion) -> str:
        """Sendet Daten an den Webservice (POST/PUT/PATCH/DELETE).
        """
        urlJetzt = f"{self.url}/verkehrsmittel/{typ}"
        if aktion == "DELETE":
            data = {"monat": monat}
        else:
            data = {"monat": monat, "anzahl": anzahl}
        try:
            if aktion == "POST":
                response = requests.post(urlJetzt, json=data)
            elif aktion == "PUT":
                response = requests.put(urlJetzt, json=data)
            elif aktion == "PATCH":
                response = requests.patch(urlJetzt, json=data)
            elif aktion == "DELETE":
                response = requests.delete(urlJetzt, json=data)
            else:
                return "Ungültige Aktion"
            if response.status_code in (200, 201, 204):
                return f"Vorgang erfolgreich {response.status_code}"
            else:
                return f"Fehler: {response.status_code} – {response.text}"
        except requests.RequestException:
            return "Keine Verbindung zum Server"

    def formatiert(self, typ, monat, jahr) -> str:
        """Gibt die Mitarbeiterdaten als html-formatierten String zurück.
        """
        if typ not in {"bus", "bim", "ubahn"}:
            return "Verkehrsmittel gibt es nicht"
        if monat < 1 or monat > 12:
            return "Ungültiger Monat"

        self.datenBekommen(typ, monat, jahr)

        if self.bekommen is None:
            return "Fehler bei der Anfrage"

        mitFormat = f"Für das Verkehrsmittel <b>{typ.capitalize()}</b> wurden folgende Mitarbeiterdaten erhoben:<br>"
        if not jahr:
            mitFormat += f"{MONATE[monat - 1]}: <b>{self.bekommen[str(monat)]}</b> Beschäftigte<br>"
        else:
            for i in range(1, 13):
                wert = self.bekommen.get(str(i), "–")
                mitFormat += f"{MONATE[i - 1]}: <b>{wert}</b> Beschäftigte<br>"
        return mitFormat

    def formatiertAlle(self) -> dict:
        """Holt die Jahresübersicht für alle 3 Verkehrsmittel und gibt sie als dict zurück.
        """
        ergebnis = {}
        for typ in ("bus", "bim", "ubahn"):
            ergebnis[typ] = self.formatiert(typ, 1, True)
        return ergebnis


if __name__ == '__main__':
    m = MyModel()
    try:
        print(m.formatiert("bus", 1, False))          # Normalfall Einzelmonat
        print(m.formatiert("ubahn", 6, True))         # Normalfall Jahresübersicht
        print(m.formatiert("auto", 1, False))         # Fehlerfall: falsches Verkehrsmittel
        print(m.formatiert("bus", 0, False))          # Fehlerfall: Monat 0
        print(m.formatiert("bim", 1, False))         # Grenzfall: erster Monat
        print(m.formatiert("bim", 12, False))        # Grenzfall: letzter Monat
        print(m.datenSenden("bus", 1, 100, "PUT"))    # Normalfall: PUT
        print(m.datenSenden("bus", 1, 10, "PATCH"))   # Normalfall: PATCH
        print(m.datenSenden("bus", 1, 0, "DELETE"))   # Normalfall: DELETE
    except Exception as e:
        print(e)