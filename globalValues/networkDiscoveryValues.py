"""network discovery values"""
# port on which the programs which use senna announce themselves, all the computers of the network receive the announcement
NETWORK_DISCOVERY_PORT = 25051

# duration (in seconds) between two announcements of a program
NETWORK_ANNOUNCEMENT_INTERVAL = 3.0

# maximum size (in bytes) of an announcement: it must stay in only one packet of the network
MAX_NETWORK_ANNOUNCEMENT_SIZE = 1400

# text written in each announcement: a message of another part of senna is never taken for an announcement
NETWORK_ANNOUNCEMENT_MARK = "sennaAnnouncement"

# duration (in seconds) of a search of the programs: two announcements can arrive, only one lost is not a problem
NETWORK_DISCOVERY_DURATION = 7.0

# address used by a server for listen on all the network cards of its computer
ALL_NETWORK_ADDRESSES = "0.0.0.0"

# roles of a program found on the network, a mod can choose another one
SENNA_HOST_SERVER = "server"
SENNA_HOST_CLIENT = "client"

# port used for wake up the computers of the network: nothing listens on it, only the reaction of the network card is useful
NETWORK_SEARCH_PORT = 9

# maximum number of addresses tried on a network: on a bigger one, only the 256 addresses around this computer are tried
MAX_SEARCHED_ADDRESSES = 512

# the addresses are tried by groups, with a short pause (in seconds) between them: the network is not overloaded
NETWORK_SEARCH_GROUP_SIZE = 32
NETWORK_SEARCH_PAUSE = 0.02

# duration (in seconds) given to the computers for answer to the search
NETWORK_SEARCH_DELAY = 3.0

# maximum duration (in seconds) of the command which gives the computers seen by the network card (Windows and macOS)
NETWORK_COMMAND_TIMEOUT = 10

# maximum duration (in seconds) of the search of the names of the computers, and number of names searched at the same time
NETWORK_NAMES_TIMEOUT = 5.0
MAX_NAME_SEARCHES = 16

# duration (in seconds) between two searches of the other computers by a network monitor
EXTERNAL_HOST_SEARCH_INTERVAL = 60.0

# duration (in seconds) without sign after which a computer is lost: 5 announcements for a program, about 5 searches for another computer (a phone often sleeps)
SENNA_HOST_LOST_DELAY = 15.0
EXTERNAL_HOST_LOST_DELAY = 300.0
