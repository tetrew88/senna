"""home page values"""
# folders of the home page and of the applications of the user, in the folder .senna of the user
HOME_FOLDER_NAME = "home"
HOME_APPLICATIONS_FOLDER_NAME = "applications"

# file of the data folder which keeps the choices of the user, and their first values
HOME_CHOICES_FILE_NAME = "home.json"
HOME_CHOICES = {
    "page": "home",
    "sideBarIsVisible": True,
    "windowIsFullScreen": False,
    "taskBarSide": "left",
    "taskBarAlignment": "start",
    "lockDelay": 300,
    "widgets": []
}

# folder of the data folder which keeps the choices of each visitor who opens the home page in a browser, and name used without account
HOME_VISITORS_FOLDER_NAME = "visitors"
HOME_VISITOR_NAME = "house"

# log of the applications started by the home page, in its data folder
HOME_APPLICATIONS_LOG_FILE_NAME = "applications.log"

# picture that an application can put in its folder, shown in place of its first letter
HOME_ICON_FILE_NAME = "icon.png"

# pages of the home page: name, then icon (without icon, the page is not in the side bar)
HOME_PAGES = {
    "home": "\u2302",
    "applications": "\u25a6",
    "notifications": "\u2709",
    "mods": "\u2726",
    "settings": "\u2699",
    "application": "",
    "notification": "",
    "widgets": "",
    "login": "",
    "account": "",
    "users": "",
    "user": "",
    "userRights": "",
    "persons": "",
    "person": "",
    "personRelations": "",
    "personPreferences": "",
    "personAuthorizations": "",
    "rightsAges": ""
}

# pages shown only to a connected user, and only to an administrator
HOME_ACCOUNT_PAGES = ["account", "users", "user", "userRights", "persons", "person", "personRelations", "personPreferences", "personAuthorizations", "rightsAges"]

# maximum number of notifications shown: on the first page, and on their own page
HOME_UNREAD_NOTIFICATIONS_COUNT = 3
HOME_NOTIFICATIONS_COUNT = 20

# file of the data folder which keeps the session of the user who wants to stay connected, and duration in seconds between two checks of the session
HOME_SESSION_FILE_NAME = "session.key"
HOME_SESSION_INTERVAL = 5

# durations in seconds: between two looks at the applications, between two looks at the widgets, and life of a message
HOME_REFRESH_INTERVAL = 1
HOME_WIDGETS_INTERVAL = 0.1
HOME_MESSAGE_DURATION = 10

# duration in seconds between two searches of new applications
HOME_MONITOR_INTERVAL = 2

# biggest height of a row of cards, smallest and biggest height of a line in a card, in pixels
HOME_ROW_HEIGHT = 250
HOME_MINIMUM_LINE_HEIGHT = 30
HOME_LINE_HEIGHT = 48

# icons of the messages
HOME_MESSAGE_ICONS = {"information": "\u2709", "good": "\u2714", "warning": "\u26a0", "error": "\u26a0"}

# length of a line of a long text (short: a phone can show it), and maximum number of lines shown
HOME_LINE_LENGTH = 36
HOME_LINES_COUNT = 6
HOME_NOTIFICATION_LINES_COUNT = 20

# main colors proposed to the user: all are light, the dark text of a button stays readable
HOME_COLORS = ["#ff8a3d", "#5cc8ff", "#5fd38d", "#ffc857", "#ff7a90", "#c59bff"]

# texts shown to the user, a daughter of GraphicInterfaceApplication can change them with get_text
HOME_DAYS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
HOME_MONTHS = ["janvier", "f\u00e9vrier", "mars", "avril", "mai", "juin", "juillet", "ao\u00fbt", "septembre", "octobre", "novembre", "d\u00e9cembre"]
HOME_TEXTS = {
    "account": "Mon compte : {}",
    "accountField": "Son compte",
    "accountOfPerson": "Compte",
    "add": "Ajouter",
    "addWidget": "Ajouter un widget",
    "agesException": "Exception : Comptes, puis Droits",
    "agesHelp": "Trop jeune ou âge pas connu : droit refusé",
    "applications": "Mes applis",
    "askFolder": "Choisis le dossier de l'appli ou du mod",
    "author": "Auteur : {}",
    "authorize": "Autoriser",
    "back": "Retour",
    "barVisible": "Barre sur le c\u00f4t\u00e9",
    "birthDateField": "Né(e) le (JJ/MM/AAAA)",
    "categoryAdmin": "Administrateur",
    "categoryInvited": "Invit\u00e9",
    "categorySuperUser": "Habitant",
    "categoryUser": "Utilisateur",
    "changed": "Appli \u00e0 autoriser",
    "changedText": "\u00ab {} \u00bb : touche ici",
    "changePassword": "Changer le mot de passe",
    "chooseFirst": "Choisir un autre mot de passe",
    "color": "Couleur",
    "confirmRemoveUser": "Touche encore pour supprimer",
    "copied": "Ajout\u00e9 : {}",
    "copiedText": "V\u00e9rifie son auteur",
    "crashed": "Plant\u00e9e",
    "createUser": "Cr\u00e9er le compte",
    "display": "Affichage",
    "drop": "D\u00e9pose une appli ici",
    "dropMod": "D\u00e9pose un mod ici",
    "dropText": "Rien n'est lanc\u00e9 sans toi",
    "everyAge": "Tout âge",
    "existing": "D\u00e9j\u00e0 install\u00e9 : {}",
    "existingText": "Enl\u00e8ve l'ancien dossier",
    "failed": "Impossible d'ajouter : {}",
    "failedCopy": "La copie a \u00e9chou\u00e9",
    "failedFolder": "Ni appli, ni mod senna",
    "fieldRefused": "À corriger : {}",
    "firstUser": "Premier compte : administrateur",
    "forgetAccess": "Oublier cette appli",
    "fullScreen": "Plein \u00e9cran",
    "identity": "Identité",
    "inProgress": "En cours",
    "languageField": "Langue (fr, en...)",
    "login": "Connexion",
    "loginButton": "Se connecter",
    "loginFailed": "Connexion refus\u00e9e",
    "loginFailedText": "Nom ou mot de passe faux",
    "loginPaused": "Trop d'essais, attends {} s",
    "loginUnavailable": "Comptes indisponibles",
    "loginVisitor": "Session termin\u00e9e, recharge la page",
    "logout": "Se d\u00e9connecter",
    "modAuthorized": "Autoris\u00e9",
    "modRestart": "Red\u00e9marre l'accueil",
    "modRestartText": "apr\u00e8s un changement",
    "mods": "Mods de l'accueil",
    "newPassword": "Nouveau, {} caract\u00e8res ou plus",
    "newPerson": "Nouvelle personne",
    "newUser": "Nouveau compte",
    "no": "Non",
    "noAccess": "Aucune appli n'a demandé d'information",
    "noAccount": "Aucun",
    "noAuthor": "inconnu",
    "noInProgress": "Aucune appli en cours",
    "noNotification": "Aucune notification",
    "noPreference": "Sans avis",
    "noRelation": "Aucun lien",
    "notificationDate": "Re\u00e7ue : {}",
    "notificationErase": "Effacer",
    "notificationFrom": "De : {}",
    "notificationRepeated": "{} ({} fois)",
    "notifications": "Notifications",
    "notificationsErase": "Tout effacer",
    "notificationsMore": "Et {} de plus",
    "notificationsRead": "Tout marquer comme lu",
    "notificationTimes": "Re\u00e7ue {} fois",
    "noWidget": "{} n'a pas de widget",
    "oldPassword": "Mot de passe actuel",
    "otherPreferences": "Autres",
    "ownPreferences": "Mes préférences",
    "password": "Mot de passe",
    "passwordAgain": "Encore une fois",
    "passwordChanged": "Mot de passe chang\u00e9",
    "passwordChangedText": "Tes autres sessions sont ferm\u00e9es",
    "passwordDifferent": "Les deux textes sont diff\u00e9rents",
    "passwordFailed": "Mot de passe refus\u00e9",
    "passwordRefused": "V\u00e9rifie le mot de passe actuel",
    "passwordTooShort": "{} caract\u00e8res ou plus",
    "pin": "Code PIN",
    "pinAgain": "Encore une fois",
    "pinButton": "Choisir ce code",
    "pinChanged": "Code PIN enregistr\u00e9",
    "pinChangedText": "Il rouvre l'\u00e9cran verrouill\u00e9",
    "pinDifferent": "Les deux codes sont diff\u00e9rents",
    "pinFailed": "Code PIN refus\u00e9",
    "pinMissing": "Tu n'as pas de code PIN",
    "pinNew": "Nouveau code, {} \u00e0 {} chiffres",
    "pinRemove": "Enlever mon code",
    "pinRemoved": "Code PIN enlev\u00e9",
    "pinRemovedText": "Ton mot de passe rouvre l'\u00e9cran",
    "pinWrong": "{} \u00e0 {} chiffres, rien d'autre",
    "openApplication": "Ouvrir ici",
    "openFailed": "Impossible de l'ouvrir ici",
    "openFailedText": "Sans fen\u00eatre, ou plant\u00e9e",
    "personAuthorizations": "Accès des applis",
    "personAccount": "compte {}",
    "personChanged": "Personnes modifiées",
    "personFailed": "Pas enregistré",
    "personFailedText": "Valeur refusée ou déjà utilisée",
    "personOfUser": "Personne : {}",
    "persons": "Personnes",
    "pictureField": "Photo (fichier)",
    "preferences": "Préférences",
    "preferencesOf": "Préférences : {}",
    "quit": "Quitter l'accueil",
    "relations": "Famille et amis",
    "relationsOf": "Famille et amis : {}",
    "removePerson": "Supprimer la personne",
    "removeUser": "Supprimer le compte",
    "resetPassword": "Donner un mot de passe",
    "resetRights": "Droits de sa cat\u00e9gorie",
    "revoke": "Retirer l'autorisation",
    "rightChanged": "{} (chang\u00e9)",
    "rightsAges": "Âges pour les droits",
    "running": "En cours",
    "save": "Enregistrer",
    "start": "Lancer",
    "startOnComputer": "Lancer sur la machine",
    "state": "\u00c9tat : {}",
    "stayConnected": "Rester connect\u00e9",
    "stop": "Arr\u00eater",
    "stopped": "Arr\u00eat\u00e9e",
    "systemFailedText": "Choisis un mot de passe pour senna",
    "systemPassword": "Mot de passe de cet ordinateur",
    "systemRefused": "Ce n'est pas le mot de passe de cet ordinateur",
    "systemUser": "Compte de base : {}",
    "themeFailed": "Couleur pas enregistr\u00e9e",
    "themeFailedText": "V\u00e9rifie graphicTheme.json",
    "title": "senna",
    "touchToStart": "Lancer {}",
    "unauthorized": "Pas autoris\u00e9e",
    "unauthorizedText": "Connais-tu son auteur ?",
    "unknownAge": "Pas connu",
    "userChanged": "Compte modifi\u00e9",
    "userChangedText": "C'est enregistr\u00e9",
    "userCreated": "Compte cr\u00e9\u00e9",
    "userCreatedText": "Touche son nom pour ses droits",
    "userFailed": "Compte refus\u00e9",
    "userFailedText": "Nom vide ou d\u00e9j\u00e0 utilis\u00e9",
    "userIsActive": "Peut se connecter",
    "userLine": "{} ({})",
    "userName": "Nom",
    "userRefused": "Impossible, dernier admin ?",
    "userRights": "Droits",
    "userRightsOf": "Droits : {}",
    "users": "Comptes",
    "version": "Version : {}",
    "waiting": "Red\u00e9marre",
    "widget": "Widget sur l'accueil",
    "widgets": "Widgets de l'accueil",
    "years": "{} ans",
    "yes": "Oui"
}
