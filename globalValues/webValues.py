"""web values: applications shown in a browser"""
# folder of the web application, in the folder .senna of the user
WEB_FOLDER_NAME = "web"

# files of its data folder: fingerprint of the password, and certificate of the https
WEB_PASSWORD_FILE_NAME = "webPassword.json"
WEB_CERTIFICATE_FILE_NAME = "webCertificate.pem"

# only the user can read these files (windows: the folder of the user already protects them)
WEB_FILE_PERMISSIONS = 0o600

# program of the folder launchers which shows an application to a visitor
WEB_WINDOW_LAUNCHER_FILE_NAME = "webWindowLauncher.py"

# value given to webWindowLauncher.py in place of the checksum of an application: it shows the home page of senna
WEB_HOME_MARK = "home"

# value given in place of it: the file which opens the graphic interface of a system follows, its window is shown in the browser
WEB_INTERFACE_MARK = "interface"

# variables of the environment read by Qt, and variable which keeps their values for the programs started from a window of a visitor
WEB_QT_VARIABLES = ["QT_QPA_PLATFORM", "QT_SCALE_FACTOR"]
WEB_ENVIRONMENT_VARIABLE = "SENNA_WEB_ENVIRONMENT"

# page given to the browser, next to the class WebServer
WEB_PAGE_FILE_NAME = "webPage.html"

# port of the server, and addresses listened: only this computer, or all the network of the house
WEB_PORT = 8443
WEB_LOCAL_ADDRESS = "127.0.0.1"
WEB_HOUSE_ADDRESS = "0.0.0.0"

# password created by senna: groups of characters easy to write on a phone, and smallest length of a password chosen by the user
WEB_PASSWORD_GROUPS = 4
WEB_PASSWORD_GROUP_SIZE = 2
WEB_PASSWORD_MINIMUM_LENGTH = 10
WEB_PASSWORD_MAXIMUM_LENGTH = 200

# work asked to the computer for each password (scrypt): a stolen file does not give the password
WEB_PASSWORD_SALT_SIZE = 16
WEB_PASSWORD_COST = 16384
WEB_PASSWORD_BLOCK_SIZE = 8

# after this number of wrong passwords, the address must wait (duration in seconds)
WEB_MAX_FAILURES = 5
WEB_FAILURES_PAUSE = 60

# session: the browser does not ask again the password during this duration (in seconds)
WEB_SESSION_SIZE = 32
WEB_SESSION_DURATION = 43200
MAX_WEB_SESSIONS = 100

# life of the certificate, and remaining life which asks a new one (in days)
WEB_CERTIFICATE_DURATION = 397
WEB_CERTIFICATE_MINIMUM_DURATION = 30

# maximum number of visitors at the same time (the home page, then one application on top of it: about 100 MB each)
MAX_WEB_VISITORS = 4

# durations in seconds: wait of an answer of the visitor, end of its window, end of the server
WEB_ANSWER_TIMEOUT = 60
WEB_WINDOW_STOP_TIMEOUT = 5
WEB_STOP_TIMEOUT = 10

# maximum sizes in bytes: message of the browser, message between the server and the window (64 MB: a whole picture)
MAX_WEB_MESSAGE_SIZE = 10000
MAX_WEB_WINDOW_MESSAGE_SIZE = 67108864

# highest number of a text sent by a browser, see read_window_message of the WebTool
MAX_WEB_REVISION = 1000000000

# size of the windows: smallest and biggest, in pixels, and biggest precision of the screen
WEB_MINIMUM_SIZE = 240
WEB_MAXIMUM_WIDTH = 2560
WEB_MAXIMUM_HEIGHT = 1600
WEB_MAXIMUM_PIXEL_RATIO = 2.0

# highest page drawn for a visitor, in pixels: its browser scrolls it alone, the rest of a higher page can not be seen
WEB_MAXIMUM_PAGE_HEIGHT = 8000

# pictures: the window is compared by squares (in pixels), quality from 0 to 100, duration in seconds between two pictures,
# and number of pictures sent before the answer of the browser (a slow phone receives fewer pictures, never late ones)
WEB_SQUARE_SIZE = 64
WEB_PICTURE_QUALITY = 88
WEB_PICTURE_INTERVAL = 0.016
MAX_WEB_WAITING_PICTURES = 2

# first byte of a message of the window: a picture, a text in json for the browser, or a request in json for the server
WEB_PICTURE_MARK = b"P"
WEB_TEXT_MARK = b"T"
WEB_REQUEST_MARK = b"R"

# mark of the page: true if the visitors have accounts, the page then also asks their name
WEB_ACCOUNTS_MARK = b'data-accounts="false"'
WEB_ACCOUNTS_IN_USE_MARK = b'data-accounts="true"'

# mark of the page replaced by the colors of the theme: the login looks like the interface opened after it
WEB_COLORS_MARK = b"/*colors*/"
WEB_PAGE_COLORS = ["background", "secondBackground", "card", "line", "text", "quietText", "accent", "accentText", "error"]

# duration in seconds between two checks of the account of a visitor who uses a window
WEB_SESSION_CHECK_INTERVAL = 5

# longest movement of the wheel of a mouse in one message, in pixels
WEB_MAXIMUM_WHEEL_MOVEMENT = 3000

# messages shown in the browser
WEB_TEXTS = {
    "accountsUnavailable": "Les comptes ne peuvent pas \u00eatre lus, regarde l'accueil de senna.",
    "badLogin": "Nom ou mot de passe incorrect.",
    "badPassword": "Mot de passe incorrect.",
    "loggedOut": "Tu es d\u00e9connect\u00e9.",
    "noAccount": "Cr\u00e9e d'abord un compte sur l'\u00e9cran de la machine.",
    "notAllowed": "Un invit\u00e9 ne peut pas ouvrir les applis.",
    "sessionEnded": "Donne encore ton mot de passe.",
    "tooManyFailures": "Trop d'essais, attends {} s.",
    "tooManyVisitors": "Trop de fen\u00eatres ouvertes en m\u00eame temps.",
    "unknownApplication": "Cette appli n'existe pas, ou n'est pas autoris\u00e9e.",
    "windowFailed": "Cette appli n'a pas de fen\u00eatre, ou elle s'est arr\u00eat\u00e9e."
}
