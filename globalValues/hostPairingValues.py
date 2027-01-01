"""host pairing values"""
# port listened by a new computer which waits for the secret key
HOST_PAIRING_PORT = 25052

# role of a new computer found on the network: it does not have the secret key yet
SENNA_HOST_WAITING = "waiting"

# texts written in the data which are not encrypted: a data of another part of senna is never taken for a pairing
HOST_PAIRING_ANNOUNCEMENT_MARK = "sennaPairingAnnouncement1"
HOST_PAIRING_HELLO_MARK = "sennaPairingHello1"

# characters of a pairing code: the ones which look alike are missing (0 and O, 1, I and L, U and V)
PAIRING_CODE_CHARACTERS = "23456789ABCDEFGHJKMNPQRSTVWXYZ"

# number of characters of a pairing code, and size of its groups: K7QF-M2XA-9TRW
# 12 characters: more than 500 million billion codes, a computer which listens to the network can not try all of them
PAIRING_CODE_LENGTH = 12
PAIRING_CODE_GROUP = 4

# size (in bytes) of a public key: number given to the other computer for create a key known only by the two
PAIRING_PUBLIC_KEY_LENGTH = 32

# size (in bytes) of the key which encrypts the pairing, and text mixed with it: it is never a key used elsewhere
PAIRING_KEY_LENGTH = 32
PAIRING_KEY_PURPOSE = b"senna host pairing"

# cost of the try of a code: about 32 MB of memory and a fraction of second, a program which tries codes is very slow
PAIRING_CODE_COST = 32768
PAIRING_CODE_BLOCK_SIZE = 8
PAIRING_CODE_PARALLELISM = 1

# maximum size (in bytes) of a data of the pairing: a bigger one is refused before it is received
MAX_HOST_PAIRING_DATA_SIZE = 8192

# steps of a pairing, in order: each encrypted data says its step, a data copied from another step is refused
HOST_PAIRING_STEP_CENTRAL = "centralKnowsTheCode"
HOST_PAIRING_STEP_NEW_HOST = "newHostKnowsTheCode"
HOST_PAIRING_STEP_SECRET_KEY = "secretKey"
HOST_PAIRING_STEP_SAVED = "secretKeySaved"
HOST_PAIRING_STEP_NOT_SAVED = "secretKeyNotSaved"

# answer of the new computer to a bad code, it is not encrypted: the two computers have no common key
HOST_PAIRING_REFUSED_ANSWER = b"refused"

# maximum duration (in seconds) of the wait of a new computer: after it, its code does not work anymore
HOST_PAIRING_DURATION = 600

# maximum duration (in seconds) of the wait of each data of the pairing
HOST_PAIRING_TIMEOUT = 15.0

# duration (in seconds) between two looks at the stop request of a new computer when nobody connects
HOST_PAIRING_LISTEN_INTERVAL = 0.5

# maximum duration (in seconds) given to the pairing in progress for end when the wait is stopped
HOST_PAIRING_STOP_TIMEOUT = 20

# number of bad codes after which a new computer stops to wait
MAX_REFUSED_PAIRING_CODES = 5

# maximum number of new computers given by a search: a program which sends false announcements can not fill the memory
MAX_WAITING_HOSTS = 32

# reasons of a failed pairing, written in the subEvent of the errors
HOST_PAIRING_ALREADY_STARTED = "already started"
HOST_PAIRING_BAD_CODE = "code not conform"
HOST_PAIRING_CODE_REFUSED = "code refused"
HOST_PAIRING_KEY_EXISTS = "secret key already present"
HOST_PAIRING_KEY_MISSING = "no secret key on this computer"
HOST_PAIRING_KEY_NOT_SAVED = "secret key not saved"
HOST_PAIRING_LOCKED = "locked class"
HOST_PAIRING_NO_ANSWER = "no answer"
HOST_PAIRING_NO_NAME = "pairing without name"
HOST_PAIRING_NOT_CONFORM = "value not conform"
HOST_PAIRING_NOT_CONFIRMED = "secret key sent but not confirmed"
HOST_PAIRING_PORT_NOT_OPENED = "port not opened"
HOST_PAIRING_TOO_MANY_CODES = "too many refused codes"
HOST_PAIRING_TOO_LONG = "nobody gave the code in time"
HOST_PAIRING_UNREACHABLE = "computer not reachable"

# number of tries of the code in the terminal
MAX_PAIRING_CODE_TRIES = 3

# answers accepted for a yes in the terminal
HOST_PAIRING_YES_ANSWERS = ["o", "oui", "y", "yes"]

# texts of pairingLauncher.py
HOST_PAIRING_CONSOLE_TEXTS = {
    "address": "Adresse affichée sur le nouveau Raspberry (vide pour arrêter) : ",
    "badCode": "Ce code n'a pas la bonne forme : 12 lettres et chiffres, exemple K7QF-M2XA-9TRW.",
    "choice": "Numéro de la machine à ajouter (vide pour arrêter) : ",
    "code": "Code affiché sur {} (vide pour arrêter) : ",
    "createKey": "Cet ordinateur n'a pas encore de clé secrète. Est-ce bien la machine centrale de senna, et faut-il créer la clé ? (o/n) : ",
    "failed": "L'ajout a échoué : {}",
    "fingerprint": "Empreinte de la clé : {} (elle doit être la même sur les deux machines)",
    "help": "Commandes : pairingLauncher.py wait (sur le nouveau Raspberry), pairingLauncher.py add (sur la machine centrale)",
    "host": "{}. {} ({})",
    "noHost": "Aucun nouveau Raspberry trouvé. Vérifie que pairingLauncher.py wait tourne dessus, sur le même réseau.",
    "paired": "C'est fait : {} est relié.",
    "searching": "Recherche des nouveaux Raspberry...",
    "stopped": "Arrêté.",
    "unreadableKey": "La clé secrète de cet ordinateur ne peut pas être lue : vérifie le fichier .senna/secret.key.",
    "waiting": "{} attend la machine centrale (adresse : {}).\nSur la machine centrale, lance : python pairingLauncher.py add",
    "waitingCode": "Code à taper là-bas : {}\nIl est valable {} minutes, une seule fois. Ne le donne à personne."
}

# explanations of the reasons, for the user
HOST_PAIRING_FAILURE_TEXTS = {
    HOST_PAIRING_BAD_CODE: "le code n'a pas la bonne forme.",
    HOST_PAIRING_CODE_REFUSED: "le code n'est pas le bon.",
    HOST_PAIRING_KEY_EXISTS: "cet ordinateur a déjà une clé secrète, elle n'est jamais remplacée (ses fichiers chiffrés ne pourraient plus être lus).",
    HOST_PAIRING_KEY_MISSING: "cet ordinateur n'a pas de clé secrète à envoyer.",
    HOST_PAIRING_KEY_NOT_SAVED: "le nouveau Raspberry n'a pas pu enregistrer la clé.",
    HOST_PAIRING_NO_ANSWER: "l'autre machine ne répond pas comme prévu. Vérifie qu'elle attend toujours et qu'elle a la même version de senna.",
    HOST_PAIRING_NOT_CONFIRMED: "la clé est partie, mais l'autre machine n'a pas confirmé. Regarde ce qu'elle affiche.",
    HOST_PAIRING_PORT_NOT_OPENED: "le port est déjà utilisé, un autre ajout est peut-être en cours sur cet ordinateur.",
    HOST_PAIRING_TOO_MANY_CODES: "trop de mauvais codes. Si ce n'était pas toi, quelqu'un d'autre essaie sur ton réseau. Relance pour avoir un nouveau code.",
    HOST_PAIRING_TOO_LONG: "personne n'a donné le code à temps. Relance pour avoir un nouveau code.",
    HOST_PAIRING_UNREACHABLE: "la machine est introuvable à cette adresse."
}
