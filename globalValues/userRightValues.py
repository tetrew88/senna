"""user right values"""
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_ALARM
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_DOOR_OPENING
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_GATE_OPENING
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_HEATING
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_LIGHTING
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_LOCKING
from globalValues.homeAutomationValues import HOME_AUTOMATION_ROLE_SHUTTER
from globalValues.userValues import USER_CATEGORY_INVITED
from globalValues.userValues import USER_CATEGORY_SUPER_USER

# maximum number of characters of the name of a right, and of its text shown to the administrator
MAX_USER_RIGHT_NAME_LENGTH = 100
MAX_USER_RIGHT_TEXT_LENGTH = 100

# ages proposed to the administrator for a right (0: everybody), and biggest one accepted
USER_RIGHTS_AGES = [0, 6, 8, 10, 12, 14, 16, 18]
MAX_USER_RIGHT_MINIMUM_AGE = 150

# maximum number of rights changed for one account
MAX_CHANGED_USER_RIGHTS = 500

# domicile: what a user can see and control
USER_RIGHT_SEE_MEASURES = "seeMeasures"
USER_RIGHT_CONTROL_LIGHTS = "controlLights"
USER_RIGHT_CONTROL_SHUTTERS = "controlShutters"
USER_RIGHT_CONTROL_HEATING = "controlHeating"
USER_RIGHT_CONTROL_DEVICES = "controlDevices"
USER_RIGHT_OPEN_DOORS = "openDoors"
USER_RIGHT_CONTROL_ALARM = "controlAlarm"
USER_RIGHT_LAUNCH_SCENARIOS = "launchScenarios"

# domicile: what a user can change
USER_RIGHT_MANAGE_SCENARIOS = "manageScenarios"
USER_RIGHT_MANAGE_PROGRAMMED_TASKS = "manageProgrammedTasks"
USER_RIGHT_MANAGE_DEVICES = "manageDevices"

# home page of senna
USER_RIGHT_USE_APPLICATIONS = "useApplications"
USER_RIGHT_CUSTOMIZE_HOME = "customizeHome"
USER_RIGHT_SEE_NOTIFICATIONS = "seeNotifications"
USER_RIGHT_ERASE_NOTIFICATIONS = "eraseNotifications"
USER_RIGHT_WRITE_NOTES = "writeNotes"
USER_RIGHT_USE_TIMERS = "useTimers"
USER_RIGHT_CHANGE_SETTINGS = "changeSettings"

# reserved to the administrators: who can add a program or change the accounts could give itself all the other rights
USER_RIGHT_MANAGE_APPLICATIONS = "manageApplications"
USER_RIGHT_MANAGE_MODS = "manageMods"
USER_RIGHT_MANAGE_USERS = "manageUsers"

# pages of the graphic interface: a user sees a page if it has one of these rights (a page which is not here: everybody)
HOME_PAGES_RIGHTS = {
    "applications": [USER_RIGHT_USE_APPLICATIONS, USER_RIGHT_MANAGE_APPLICATIONS],
    "application": [USER_RIGHT_USE_APPLICATIONS, USER_RIGHT_MANAGE_APPLICATIONS],
    "notifications": [USER_RIGHT_SEE_NOTIFICATIONS],
    "notification": [USER_RIGHT_SEE_NOTIFICATIONS],
    "widgets": [USER_RIGHT_CUSTOMIZE_HOME],
    "mods": [USER_RIGHT_MANAGE_MODS],
    "users": [USER_RIGHT_MANAGE_USERS],
    "user": [USER_RIGHT_MANAGE_USERS],
    "userRights": [USER_RIGHT_MANAGE_USERS],
    "persons": [USER_RIGHT_MANAGE_USERS],
    "person": [USER_RIGHT_MANAGE_USERS],
    "personRelations": [USER_RIGHT_MANAGE_USERS],
    "personAuthorizations": [USER_RIGHT_MANAGE_USERS],
    "rightsAges": [USER_RIGHT_MANAGE_USERS]
}

# rights of the core, in the order shown to the administrator
# text: text shown, categories: categories which have the right by default (with their daughters, an administrator has all the rights)
# minimumAge can be added: age needed for have the right, 0 or nothing for everybody. The administrator can choose another one in the interface
USER_RIGHTS = {
    USER_RIGHT_SEE_MEASURES: {"text": "Voir les mesures", "categories": [USER_CATEGORY_INVITED, USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CONTROL_LIGHTS: {"text": "Commander les lampes", "categories": [USER_CATEGORY_INVITED, USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CONTROL_SHUTTERS: {"text": "Commander les volets", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CONTROL_HEATING: {"text": "Régler le chauffage", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CONTROL_DEVICES: {"text": "Commander les autres appareils", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_OPEN_DOORS: {"text": "Ouvrir portes et portails", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CONTROL_ALARM: {"text": "Commander l'alarme", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_LAUNCH_SCENARIOS: {"text": "Lancer un scénario", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_MANAGE_SCENARIOS: {"text": "Modifier les scénarios", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_MANAGE_PROGRAMMED_TASKS: {"text": "Modifier les tâches programmées", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_MANAGE_DEVICES: {"text": "Ajouter et régler les appareils", "categories": []},
    USER_RIGHT_USE_APPLICATIONS: {"text": "Lancer les applis", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CUSTOMIZE_HOME: {"text": "Choisir les widgets et l'affichage", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_SEE_NOTIFICATIONS: {"text": "Voir les notifications", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_ERASE_NOTIFICATIONS: {"text": "Effacer toutes les notifications", "categories": []},
    USER_RIGHT_WRITE_NOTES: {"text": "Écrire les notes et les courses", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_USE_TIMERS: {"text": "Utiliser les minuteurs", "categories": [USER_CATEGORY_SUPER_USER]},
    USER_RIGHT_CHANGE_SETTINGS: {"text": "Changer les réglages", "categories": []},
    USER_RIGHT_MANAGE_APPLICATIONS: {"text": "Ajouter et autoriser les applis", "categories": []},
    USER_RIGHT_MANAGE_MODS: {"text": "Ajouter et autoriser les mods", "categories": []},
    USER_RIGHT_MANAGE_USERS: {"text": "Gérer les comptes", "categories": []}
}
USER_RIGHTS_FOR_ADMIN = [USER_RIGHT_MANAGE_APPLICATIONS, USER_RIGHT_MANAGE_MODS, USER_RIGHT_MANAGE_USERS]

# rights needed for give an order to a device: an order without precise role can touch all the devices, it needs all of them
USER_RIGHTS_OF_CONTROL = [USER_RIGHT_CONTROL_LIGHTS, USER_RIGHT_CONTROL_SHUTTERS, USER_RIGHT_CONTROL_HEATING, USER_RIGHT_CONTROL_DEVICES, USER_RIGHT_OPEN_DOORS, USER_RIGHT_CONTROL_ALARM]

# right needed by the role of a device (any other role: USER_RIGHT_CONTROL_DEVICES)
HOME_AUTOMATION_ROLES_RIGHTS = {
    HOME_AUTOMATION_ROLE_LIGHTING: USER_RIGHT_CONTROL_LIGHTS,
    HOME_AUTOMATION_ROLE_SHUTTER: USER_RIGHT_CONTROL_SHUTTERS,
    HOME_AUTOMATION_ROLE_HEATING: USER_RIGHT_CONTROL_HEATING,
    HOME_AUTOMATION_ROLE_DOOR_OPENING: USER_RIGHT_OPEN_DOORS,
    HOME_AUTOMATION_ROLE_GATE_OPENING: USER_RIGHT_OPEN_DOORS,
    HOME_AUTOMATION_ROLE_LOCKING: USER_RIGHT_OPEN_DOORS,
    HOME_AUTOMATION_ROLE_ALARM: USER_RIGHT_CONTROL_ALARM
}

# states of a right of an account: changed by the administrator, or the one of its category
USER_RIGHT_ALLOWED = "allowed"
USER_RIGHT_REFUSED = "refused"
USER_RIGHT_DEFAULT = "default"

# minimum ages chosen by the administrator, and log of the refused rights, in the folder of the accounts
USER_RIGHTS_FILE_NAME = "rights.sen"
USER_RIGHTS_LOG_FILE_NAME = "rights.log"
