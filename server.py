from flask import Flask, jsonify, request, make_response
from http import HTTPStatus

app = Flask(__name__)
app.json.ensure_ascii = False

verkehrsmittel = {
    "bus":   {m: 50 + m * 5 for m in range(1, 13)},
    "bim":  {m: 60 + m * 5 for m in range(1, 13)},
    "ubahn": {m: 15 + m * 5 for m in range(1, 13)}
}

min_wert = 0
max_wert = 250


@app.route('/verkehrsmittel/<string:typ>', methods=['GET'])
def get_mitarbeiter(typ):
    if typ not in verkehrsmittel:
        return make_response("Verkehrsmittel nicht gefunden", HTTPStatus.NOT_FOUND)
    monat = request.args.get('monat', type=int, default=None)
    if monat is not None:
        if 1 <= monat <= 12:
            if monat in verkehrsmittel[typ]:
                return jsonify({monat: verkehrsmittel[typ][monat]}), HTTPStatus.OK
            else:
                return make_response("Monat nicht gefunden", HTTPStatus.NOT_FOUND)
        else:
            return make_response("Monat muss zwischen 1 und 12 liegen", HTTPStatus.BAD_REQUEST)
    return jsonify(verkehrsmittel[typ]), HTTPStatus.OK


@app.route('/verkehrsmittel/<string:typ>', methods=['POST'])
def post_mitarbeiter(typ):
    if typ not in verkehrsmittel:
        return make_response("Verkehrsmittel nicht gefunden", HTTPStatus.NOT_FOUND)
    data = request.json
    monat = data.get('monat')
    anzahl = data.get('anzahl')
    if not isinstance(monat, int) or not isinstance(anzahl, int):
        return make_response("Monat muss Ganzzahl, Anzahl muss Ganzzahl sein", HTTPStatus.BAD_REQUEST)
    if not 1 <= monat <= 12:
        return make_response("Monat muss zwischen 1 und 12 liegen", HTTPStatus.BAD_REQUEST)
    if not min_wert <= anzahl <= max_wert:
        return make_response(f"Anzahl muss zwischen {min_wert} und {max_wert} liegen", HTTPStatus.BAD_REQUEST)
    if monat in verkehrsmittel[typ]:
        return make_response("Monat bereits vorhanden", HTTPStatus.CONFLICT)
    verkehrsmittel[typ][monat] = anzahl
    return jsonify({monat: anzahl}), HTTPStatus.CREATED


@app.route('/verkehrsmittel/<string:typ>', methods=['PUT'])
def put_mitarbeiter(typ):
    if typ not in verkehrsmittel:
        return make_response("Verkehrsmittel nicht gefunden", HTTPStatus.NOT_FOUND)
    data = request.json
    monat = data.get('monat')
    anzahl = data.get('anzahl')
    if not isinstance(monat, int) or not isinstance(anzahl, int):
        return make_response("Monat muss Ganzzahl, Anzahl muss Ganzzahl sein", HTTPStatus.BAD_REQUEST)
    if not 1 <= monat <= 12:
        return make_response("Monat muss zwischen 1 und 12 liegen", HTTPStatus.BAD_REQUEST)
    if not min_wert <= anzahl <= max_wert:
        return make_response(f"Anzahl muss zwischen {min_wert} und {max_wert} liegen", HTTPStatus.BAD_REQUEST)
    if monat not in verkehrsmittel[typ]:
        return make_response("Monat nicht gefunden", HTTPStatus.NOT_FOUND)
    verkehrsmittel[typ][monat] = anzahl
    return jsonify({monat: anzahl}), HTTPStatus.OK


@app.route('/verkehrsmittel/<string:typ>', methods=['PATCH'])
def patch_mitarbeiter(typ):
    if typ not in verkehrsmittel:
        return make_response("Verkehrsmittel nicht gefunden", HTTPStatus.NOT_FOUND)
    data = request.json
    monat = data.get('monat')
    delta = data.get('anzahl')
    if not isinstance(monat, int) or not isinstance(delta, int):
        return make_response("Monat muss Ganzzahl, Delta muss Ganzzahl sein", HTTPStatus.BAD_REQUEST)
    if not 1 <= monat <= 12:
        return make_response("Monat muss zwischen 1 und 12 liegen", HTTPStatus.BAD_REQUEST)
    if monat not in verkehrsmittel[typ]:
        return make_response("Monat nicht gefunden", HTTPStatus.NOT_FOUND)
    neuer_wert = verkehrsmittel[typ][monat] + delta
    if not min_wert <= neuer_wert <= max_wert:
        return make_response(f"Ergebnis muss zwischen {min_wert} und {max_wert} liegen", HTTPStatus.BAD_REQUEST)
    verkehrsmittel[typ][monat] = neuer_wert
    return jsonify({monat: neuer_wert}), HTTPStatus.OK


@app.route('/verkehrsmittel/<string:typ>', methods=['DELETE'])
def delete_mitarbeiter(typ):
    if typ not in verkehrsmittel:
        return make_response("Verkehrsmittel nicht gefunden", HTTPStatus.NOT_FOUND)
    data = request.json
    monat = data.get('monat')
    if not isinstance(monat, int):
        return make_response("Monat muss eine Ganzzahl sein", HTTPStatus.BAD_REQUEST)
    if not 1 <= monat <= 12:
        return make_response("Monat muss zwischen 1 und 12 liegen", HTTPStatus.BAD_REQUEST)
    if monat in verkehrsmittel[typ]:
        del verkehrsmittel[typ][monat]
        return '', HTTPStatus.NO_CONTENT
    else:
        return make_response("Monat nicht gefunden", HTTPStatus.NOT_FOUND)


@app.route('/', methods=['GET'])
def index():
    usage = {
        "GET /verkehrsmittel/<typ>?monat=<monat>": {
            "Beschreibung": "Gibt die Mitarbeiterzahl für ein bestimmtes Verkehrsmittel und Monat zurück.",
            "Parameter": {
                "typ": "bus, tram oder ubahn",
                "monat": "Ganzzahl zwischen 1 und 12"
            }
        },
        "GET /verkehrsmittel/<typ>": {
            "Beschreibung": "Gibt alle Monatswerte für ein bestimmtes Verkehrsmittel zurück.",
            "Parameter": {
                "typ": "bus, tram oder ubahn"
            }
        },
        "POST /verkehrsmittel/<typ>": {
            "Beschreibung": "Fügt einen neuen Monatswert hinzu.",
            "RequestBody (JSON)": {"monat": 1, "anzahl": 50}
        },
        "PUT /verkehrsmittel/<typ>": {
            "Beschreibung": "Überschreibt die Mitarbeiterzahl für einen Monat.",
            "RequestBody (JSON)": {"monat": 1, "anzahl": 60}
        },
        "PATCH /verkehrsmittel/<typ>": {
            "Beschreibung": "Modifiziert einen Eintrag teilweise (Delta-Wert).",
            "RequestBody (JSON)": {"monat": 1, "anzahl": 10}
        },
        "DELETE /verkehrsmittel/<typ>": {
            "Beschreibung": "Löscht den Eintrag für einen Monat.",
            "RequestBody (JSON)": {"monat": 1}
        }
    }
    return jsonify(usage), HTTPStatus.OK


if __name__ == '__main__':
    app.run(debug=False, host='127.0.0.1', port=5000)