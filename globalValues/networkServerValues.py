"""network server values"""
# port listened by a network server if no other one is chosen
NETWORK_SERVER_PORT = 25050

# maximum number of connections accepted at the same time by a network server
MAX_NETWORK_SERVER_CLIENTS = 32

# maximum number of characters of the name of a program on the network
MAX_NETWORK_NAME_LENGTH = 100

# duration (in seconds) given to a new client for send its first message: after it, its connection is closed
NETWORK_IDENTIFICATION_TIMEOUT = 10.0

# duration (in seconds) between two looks at the stop request of a network server when nobody connects
NETWORK_SERVER_LISTEN_INTERVAL = 0.5

# very short pause (in seconds) of a network server after a wait without result: the processor is never overloaded
NETWORK_SERVER_PAUSE = 0.05

# maximum duration (in seconds) given to the messages in progress for end when a network server is stopped
NETWORK_SERVER_STOP_TIMEOUT = 15

# a message signed before the start of the server is refused, with a small margin (in seconds) for the clocks
NETWORK_SERVER_START_MARGIN = 1.0

# subjects of the messages used by the network classes: a client gives its name, the server accepts it, an event is sent
CLIENT_IDENTIFICATION_SUBJECT = "clientIdentification"
CLIENT_ACCEPTED_SUBJECT = "clientAccepted"
NETWORK_EVENT_SUBJECT = "event"
