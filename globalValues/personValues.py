"""person values"""
# maximum number of characters of a name, of a short information (phone, favorite artist...), and of a long one (address, path of the picture)
MAX_PERSON_NAME_LENGTH = 100
MAX_PERSON_TEXT_LENGTH = 200
MAX_PERSON_LONG_TEXT_LENGTH = 1000

# maximum number of contacts, of relations and of preferences of a person, and of values in a list of a preference
MAX_PERSON_CONTACTS = 50
MAX_PERSON_RELATIONS = 200
MAX_PERSON_PREFERENCES = 500
MAX_PERSON_PREFERENCE_VALUES = 100

# link of a person with the house: resident: lives here, relative: family or friend who often comes, guest: comes rarely
PERSON_STATUS_RESIDENT = "resident"
PERSON_STATUS_RELATIVE = "relative"
PERSON_STATUS_GUEST = "guest"
PERSON_STATUSES = {
    PERSON_STATUS_RESIDENT: "Habite ici",
    PERSON_STATUS_RELATIVE: "Proche",
    PERSON_STATUS_GUEST: "Invité"
}

# first year accepted in a birth date, and age of a person whose birth date is not known
MIN_BIRTH_YEAR = 1900
UNKNOWN_AGE = -1

# groups of ages: first age of each one, from the youngest to the oldest
PERSON_AGE_GROUP_CHILD = "child"
PERSON_AGE_GROUP_TEENAGER = "teenager"
PERSON_AGE_GROUP_ADULT = "adult"
PERSON_AGE_GROUPS = {
    PERSON_AGE_GROUP_CHILD: 0,
    PERSON_AGE_GROUP_TEENAGER: 13,
    PERSON_AGE_GROUP_ADULT: 18
}

# contacts proposed by the interface, a program can add others
PERSON_CONTACTS = {
    "phone": "Téléphone",
    "email": "Adresse mail",
    "address": "Adresse",
    "emergency": "À prévenir en cas d'urgence"
}

# relations between two persons: what the other one is for the person. inverse: what the person is for the other one
PERSON_RELATIONS = {
    "partner": {"text": "Conjoint", "inverse": "partner"},
    "parent": {"text": "Parent", "inverse": "child"},
    "child": {"text": "Enfant", "inverse": "parent"},
    "sibling": {"text": "Frère ou soeur", "inverse": "sibling"},
    "grandparent": {"text": "Grand-parent", "inverse": "grandchild"},
    "grandchild": {"text": "Petit-enfant", "inverse": "grandparent"},
    "family": {"text": "Famille", "inverse": "family"},
    "friend": {"text": "Ami", "inverse": "friend"}
}

# informations of a person that a program can ask, in the order shown to the administrator (the preferences are added to them)
# text: text shown, attribute: name of the attribute of Person
PERSON_INFORMATION_BIRTH_DATE = "birthDate"
PERSON_INFORMATION_PICTURE = "picture"
PERSON_INFORMATIONS = {
    "name": {"text": "Nom affiché", "attribute": "personName"},
    "firstName": {"text": "Prénom", "attribute": "personFirstName"},
    "lastName": {"text": "Nom de famille", "attribute": "personLastName"},
    "status": {"text": "Lien avec la maison", "attribute": "personStatus"},
    PERSON_INFORMATION_PICTURE: {"text": "Photo", "attribute": "personPicturePath"},
    "language": {"text": "Langue", "attribute": "personLanguage"},
    "age": {"text": "Âge", "attribute": "personAge"},
    PERSON_INFORMATION_BIRTH_DATE: {"text": "Date de naissance", "attribute": "personBirthDate"},
    "contacts": {"text": "Contacts", "attribute": "personContacts"},
    "relations": {"text": "Famille et amis", "attribute": "personRelations"}
}

# informations never given to another computer: it receives the age in place of the birth date, and it can not open the file of the picture
PERSON_LOCAL_INFORMATIONS = [PERSON_INFORMATION_BIRTH_DATE, PERSON_INFORMATION_PICTURE]

# states of an information of a person, written in an event in place of its value
PERSON_INFORMATION_DEFINED = "defined"
PERSON_INFORMATION_ERASED = "erased"

# kinds of values of a preference
# choice: one of the choices, choices: several of them, texts: list of free texts, time: text like 07:30
PERSON_PREFERENCE_KIND_BOOLEAN = "boolean"
PERSON_PREFERENCE_KIND_NUMBER = "number"
PERSON_PREFERENCE_KIND_TEXT = "text"
PERSON_PREFERENCE_KIND_TEXTS = "texts"
PERSON_PREFERENCE_KIND_TIME = "time"
PERSON_PREFERENCE_KIND_CHOICE = "choice"
PERSON_PREFERENCE_KIND_CHOICES = "choices"
PERSON_PREFERENCE_KINDS = [
    PERSON_PREFERENCE_KIND_BOOLEAN,
    PERSON_PREFERENCE_KIND_NUMBER,
    PERSON_PREFERENCE_KIND_TEXT,
    PERSON_PREFERENCE_KIND_TEXTS,
    PERSON_PREFERENCE_KIND_TIME,
    PERSON_PREFERENCE_KIND_CHOICE,
    PERSON_PREFERENCE_KIND_CHOICES
]

# groups of preferences of the core, in the order shown to the user. A program can write another name of group: it is shown as it is
PERSON_PREFERENCE_GROUPS = {
    "comfort": "Confort",
    "day": "Journée",
    "music": "Musique",
    "films": "Films et séries",
    "games": "Jeux",
    "food": "Alimentation",
    "interface": "Affichage"
}

# preferences of the core: all optional
# text: text shown, group: see above, kind: see above, then choices ({value: text}), minimum, maximum and unit if they are useful
PERSON_PREFERENCES = {
    "dayTemperature": {"text": "Température le jour", "group": "comfort", "kind": PERSON_PREFERENCE_KIND_NUMBER, "minimum": 5, "maximum": 30, "unit": "°C"},
    "nightTemperature": {"text": "Température la nuit", "group": "comfort", "kind": PERSON_PREFERENCE_KIND_NUMBER, "minimum": 5, "maximum": 30, "unit": "°C"},
    "lightBrightness": {"text": "Intensité des lampes", "group": "comfort", "kind": PERSON_PREFERENCE_KIND_NUMBER, "minimum": 0, "maximum": 100, "unit": "%"},
    "lightTone": {"text": "Lumière", "group": "comfort", "kind": PERSON_PREFERENCE_KIND_CHOICE, "choices": {"warm": "Chaude", "neutral": "Neutre", "cold": "Froide"}},
    "lightColor": {"text": "Couleur préférée", "group": "comfort", "kind": PERSON_PREFERENCE_KIND_TEXT},
    "wakeUpTime": {"text": "Lever en semaine", "group": "day", "kind": PERSON_PREFERENCE_KIND_TIME},
    "bedTime": {"text": "Coucher en semaine", "group": "day", "kind": PERSON_PREFERENCE_KIND_TIME},
    "weekendWakeUpTime": {"text": "Lever le week-end", "group": "day", "kind": PERSON_PREFERENCE_KIND_TIME},
    "weekendBedTime": {"text": "Coucher le week-end", "group": "day", "kind": PERSON_PREFERENCE_KIND_TIME},
    "musicStyles": {"text": "Styles de musique", "group": "music", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "musicArtists": {"text": "Artistes préférés", "group": "music", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "musicVolume": {"text": "Volume", "group": "music", "kind": PERSON_PREFERENCE_KIND_NUMBER, "minimum": 0, "maximum": 100, "unit": "%"},
    "filmStyles": {"text": "Genres préférés", "group": "films", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "filmLanguage": {"text": "Langue", "group": "films", "kind": PERSON_PREFERENCE_KIND_CHOICE, "choices": {"translated": "Version française", "original": "Version originale"}},
    "filmSubtitles": {"text": "Sous-titres", "group": "films", "kind": PERSON_PREFERENCE_KIND_BOOLEAN},
    "gameStyles": {"text": "Styles de jeux", "group": "games", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "foodDiets": {"text": "Régimes", "group": "food", "kind": PERSON_PREFERENCE_KIND_CHOICES, "choices": {"vegetarian": "Végétarien", "vegan": "Végan", "noPork": "Sans porc", "noGluten": "Sans gluten", "noLactose": "Sans lactose"}},
    "foodAllergies": {"text": "Allergies", "group": "food", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "foodLikes": {"text": "Plats préférés", "group": "food", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "foodDislikes": {"text": "N'aime pas", "group": "food", "kind": PERSON_PREFERENCE_KIND_TEXTS},
    "interfaceTheme": {"text": "Thème", "group": "interface", "kind": PERSON_PREFERENCE_KIND_CHOICE, "choices": {"light": "Clair", "dark": "Sombre", "automatic": "Automatique"}},
    "interfaceTextSize": {"text": "Taille du texte", "group": "interface", "kind": PERSON_PREFERENCE_KIND_CHOICE, "choices": {"small": "Petite", "normal": "Normale", "big": "Grande"}},
    "interfaceNotifications": {"text": "Recevoir les notifications", "group": "interface", "kind": PERSON_PREFERENCE_KIND_BOOLEAN}
}

# maximum number of preferences added by the programs, and of programs which ask informations
MAX_PROGRAMS_PREFERENCES = 1000
MAX_PERSON_AUTHORIZATIONS = 500

# kinds of programs which read the informations of the persons
PERSON_AUTHORIZATION_KIND_APPLICATION = "application"
PERSON_AUTHORIZATION_KIND_MOD = "mod"
PERSON_AUTHORIZATION_KIND_SYSTEM = "system"
PERSON_AUTHORIZATION_KINDS = {
    PERSON_AUTHORIZATION_KIND_APPLICATION: "Appli",
    PERSON_AUTHORIZATION_KIND_MOD: "Mod",
    PERSON_AUTHORIZATION_KIND_SYSTEM: "Système"
}

# states of the access of a program to an information
PERSON_AUTHORIZATION_ASKED = "asked"
PERSON_AUTHORIZATION_ALLOWED = "allowed"
PERSON_AUTHORIZATION_REFUSED = "refused"

# files of the persons, in the folder of the accounts: each one is encrypted with its own key
PERSONS_FILE_NAME = "persons.sen"
PERSON_PREFERENCES_FILE_NAME = "personPreferences.sen"
PERSON_AUTHORIZATIONS_FILE_NAME = "personAuthorizations.sen"
PERSONS_LOG_FILE_NAME = "persons.log"
