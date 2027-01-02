"""user values"""
# categories of users: names of the classes, a category has all the rights of its mothers
# User: common to all, Invited: guest, SuperUser: person who lives in the house, Admin: SuperUser who manages senna
USER_CATEGORY_BASIC = "User"
USER_CATEGORY_INVITED = "Invited"
USER_CATEGORY_SUPER_USER = "SuperUser"
USER_CATEGORY_ADMIN = "Admin"

# categories proposed for a new account
USER_CATEGORIES = [USER_CATEGORY_INVITED, USER_CATEGORY_SUPER_USER, USER_CATEGORY_ADMIN]

# maximum number of characters of the name of an account
MAX_USER_NAME_LENGTH = 32

# number of characters of a password: a longer text is refused before any work
MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 128

# number of digits of a PIN code: it only gives back a locked session, never a new one
MIN_PIN_LENGTH = 4
MAX_PIN_LENGTH = 8

# number of wrong PIN codes accepted one after the other: the password is then needed
MAX_PIN_ERRORS = 5

# fingerprint of a password (scrypt): slow on purpose, somebody who steals the accounts can only try few passwords by second
# cost 2 ** 15, 8 blocks: 32 MB of memory, 3 passes. A new account uses these values, the old ones keep their own until the next login
PASSWORD_HASH_NAME = "scrypt"
PASSWORD_HASH_COST = 15
PASSWORD_HASH_BLOCKS = 8
PASSWORD_HASH_PASSES = 3
PASSWORD_HASH_LENGTH = 32
PASSWORD_SALT_LENGTH = 16

# biggest values accepted in a fingerprint read in a file: a modified file can not block the computer
MAX_PASSWORD_HASH_COST = 17
MAX_PASSWORD_HASH_BLOCKS = 16
MAX_PASSWORD_HASH_PASSES = 8
MAX_PASSWORD_HASH_MEMORY = 300 * 1024 * 1024

# size (in bytes) of the token of a session: nobody can guess it
USER_SESSION_TOKEN_SIZE = 32

# maximum number of characters of a received token, and of the address of a visitor
MAX_USER_TOKEN_LENGTH = 200
MAX_USER_ADDRESS_LENGTH = 200

# life (in seconds) of a session: 12 hours, or 30 days if the user wants to stay connected
USER_SESSION_DURATION = 12 * 3600
USER_LONG_SESSION_DURATION = 30 * 24 * 3600

# number of wrong passwords accepted before a pause: for one name from one address, for all the names from one address, for one name from all the addresses
MAX_LOGIN_ERRORS = 5
MAX_ADDRESS_LOGIN_ERRORS = 20
MAX_NAME_LOGIN_ERRORS = 50

# pause (in seconds) after too many wrong passwords: it is doubled at each new error, until its maximum
LOGIN_PAUSE_DURATION = 60
MAX_LOGIN_PAUSE_DURATION = 3600

# duration (in seconds) after which the old wrong passwords are forgotten, and maximum number of names and addresses watched
LOGIN_ERRORS_DURATION = 2 * 3600
MAX_LOGIN_ERRORS_RECORDS = 10000

# folder of the accounts in the folder .senna of the user, with their file and the key which encrypts it
USERS_FOLDER_NAME = "users"
USERS_FILE_NAME = "users.sen"
USERS_KEY_FILE_NAME = "users.key"
USERS_LOG_FILE_NAME = "users.log"
USERS_LOCK_EXTENSION = ".lock"

# duration (in seconds) given to another program for end its own change of the accounts, and between two tries
USERS_LOCK_TIMEOUT = 5.0
USERS_LOCK_INTERVAL = 0.02

# duration (in seconds) of the tries for read the file of the accounts
USERS_READ_DURATION = 0.2

# messages used by the other programs for ask a login to homeAutomationSystem
USER_REQUEST_SUBJECT = "userRequest"
USER_ANSWER_SUBJECT = "userAnswer"

# duration (in seconds) given to homeAutomationSystem for answer, and maximum number of requests which wait
USER_REQUEST_TIMEOUT = 15.0
MAX_USER_REQUESTS = 64

# texts of the management of the accounts in a terminal (see UserConsole)
USER_CONSOLE_TEXTS = {
    "badPassword": "Mot de passe trop court, ou les deux textes sont différents.",
    "category": "Catégorie ({}) : ",
    "failed": "Refusé : vérifie le nom, la catégorie et le mot de passe.",
    "firstUser": "Aucun compte : crée le premier administrateur.",
    "help": "Commandes : userLauncher.py, userLauncher.py create, userLauncher.py password NOM",
    "name": "Nom : ",
    "password": "Mot de passe ({} caractères ou plus, il ne s'affiche pas) : ",
    "passwordAgain": "Encore une fois : ",
    "systemFailed": "Le mot de passe de cet ordinateur n'est pas utilisable ici : choisis-en un pour senna.",
    "systemPassword": "Mot de passe de {} sur cet ordinateur (il ne s'affiche pas, vide pour en choisir un autre) : ",
    "unavailable": "Les comptes ne peuvent pas être lus : vérifie le dossier .senna/users.",
    "user": "- {} ({})"
}

# check of the password of the session of the computer (linux and macOS: PAM, windows: LogonUserW)
# libraries and services of PAM tried one after the other, answers of PAM: success, wrong password
PAM_LIBRARIES = ["libpam.so.0", "/usr/lib/libpam.2.dylib"]
PAM_SERVICES_FOLDER = "/etc/pam.d"
PAM_SERVICES = ["login", "checkpw", "common-auth", "system-auth"]
PAM_SUCCESS_CODE = 0
PAM_WRONG_PASSWORD_CODE = 7
PAM_HIDDEN_QUESTION = 1

# LogonUserW: a login "by the network" does not open a session, and answer of windows for a wrong password
WINDOWS_LOGON_NETWORK = 3
WINDOWS_LOGON_PROVIDER = 0
WINDOWS_WRONG_PASSWORD_CODE = 1326

# link of an account with a person, written in the events
USER_PERSON_LINKED = "linked"
USER_PERSON_UNLINKED = "unlinked"
