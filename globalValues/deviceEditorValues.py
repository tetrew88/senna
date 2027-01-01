"""values of the elements which change a device: HomeAutomationDeviceEditor and HomeAutomationDeviceValueEditor"""
# sizes in pixels: a row of the editor, smallest width of a column, a switch, a button, a palette of colors, a field
DEVICE_EDITOR_ROW_HEIGHT = 40
DEVICE_EDITOR_COLUMN_WIDTH = 300
DEVICE_EDITOR_SWITCH_WIDTH = 60
DEVICE_EDITOR_BUTTON_WIDTH = 40
DEVICE_EDITOR_SEND_WIDTH = 110
DEVICE_EDITOR_PALETTE_HEIGHT = 220
DEVICE_EDITOR_FIELD_HEIGHT = 44

# maximum number of values shown together: a Z-Wave device can have 100 settings, the next ones are on the next page
DEVICE_EDITOR_MAX_VALUES = 20

# maximum number of steps of a slider: with more, the finger can not choose the number, the user writes it
DEVICE_EDITOR_MAX_STEPS = 1000

# texts shown to the user, a daughter of HomeAutomationDeviceEditor can change them with get_text
DEVICE_EDITOR_TEXTS = {
    "allValues": "Tous les r\u00e9glages",
    "disabled": "D\u00e9sactiv\u00e9 : il ne re\u00e7oit aucun ordre",
    "hidden": "cach\u00e9",
    "next": "Suite",
    "noDevice": "Aucun appareil choisi",
    "noValue": "Rien \u00e0 r\u00e9gler",
    "off": "non",
    "on": "oui",
    "page": "Page {} / {}",
    "previous": "Retour",
    "refused": "refus\u00e9",
    "send": "Changer",
    "unknown": "inconnu",
    "unreachable": "Ne r\u00e9pond pas : il ne re\u00e7oit aucun ordre",
    "waiting": "{} (demand\u00e9)"
}

# words written by the core (keys of the values, attributes, roles, types, gestures) and their text for the user: the other ones are shown as they are
DEVICE_EDITOR_WORDS = {
    "on": "Allum\u00e9",
    "brightness": "Luminosit\u00e9",
    "color": "Couleur",
    "detected": "D\u00e9tection",
    "measure": "Mesure",
    "position": "Position",
    "movement": "Mouvement",
    "doorLocked": "Verrouill\u00e9e",
    "jammed": "Bloqu\u00e9e",
    "wantedTemperature": "Temp\u00e9rature voulue",
    "thermostatMode": "Mode",
    "valveOpen": "Ouverte",
    "volume": "Volume",
    "homeAutomationDeviceName": "Nom",
    "homeAutomationDevicePlaceId": "Pi\u00e8ce",
    "homeAutomationDeviceRole": "R\u00f4le",
    "homeAutomationDeviceManufacturer": "Fabricant",
    "homeAutomationDeviceModel": "Mod\u00e8le",
    "isActive": "Activ\u00e9",
    "lightBulbSocket": "Culot de l'ampoule",
    "ledStripLength": "Longueur du ruban",
    "ledStripLedCount": "Nombre de LED",
    "relayPulseDuration": "Dur\u00e9e avant l'arr\u00eat",
    "binarySensorType": "Ce qu'il d\u00e9tecte",
    "measureSensorType": "Ce qu'il mesure",
    "coverType": "Type de fermeture",
    "valveType": "Ce qui passe dedans",
    "sirenMaximumDuration": "Dur\u00e9e maximum",
    "unknown": "Inconnu",
    "lighting": "\u00c9clairage",
    "doorOpening": "Porte",
    "gateOpening": "Portail",
    "shutter": "Volet",
    "heating": "Chauffage",
    "ventilation": "Ventilation",
    "watering": "Arrosage",
    "socket": "Prise",
    "alarm": "Alarme",
    "locking": "Serrure",
    "opening": "Ouverture",
    "closing": "Fermeture",
    "stopped": "Arr\u00eat",
    "blind": "Store",
    "curtain": "Rideau",
    "awning": "Store banne",
    "garageDoor": "Porte de garage",
    "gate": "Portail",
    "off": "\u00c9teint",
    "heat": "Chauffer",
    "cool": "Refroidir",
    "auto": "Automatique",
    "water": "Eau",
    "motion": "Mouvement",
    "presence": "Pr\u00e9sence",
    "door": "Porte",
    "window": "Fen\u00eatre",
    "leak": "Fuite d'eau",
    "smoke": "Fum\u00e9e",
    "gas": "Gaz",
    "vibration": "Vibration",
    "temperature": "Temp\u00e9rature",
    "humidity": "Humidit\u00e9",
    "luminosity": "Lumi\u00e8re",
    "pressure": "Pression",
    "power": "Puissance",
    "energy": "\u00c9nergie",
    "airQuality": "Qualit\u00e9 de l'air",
    "short press": "Appui court",
    "double press": "Double appui",
    "triple press": "Triple appui",
    "long press": "Appui long",
    "release": "Rel\u00e2ch\u00e9",
    "swipe up": "Glissement vers le haut",
    "swipe down": "Glissement vers le bas"
}
