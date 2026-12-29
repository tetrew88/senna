"""network values"""
# port which is not known, and highest port accepted by the computers
UNKNOWN_NETWORK_PORT = -1
MAX_NETWORK_PORT = 65535

# address of the computer itself: a program which listens on it is not visible from the other computers
LOCAL_NETWORK_ADDRESS = "127.0.0.1"

# maximum number of characters of the name of a computer on a network
MAX_HOST_LENGTH = 253

# maximum durations (in seconds) of the network operations: connect to a computer, wait for a connection or for a data, transmit a data already started
NETWORK_CONNECTION_TIMEOUT = 5.0
NETWORK_WAIT_TIMEOUT = 10.0
NETWORK_TRANSFER_TIMEOUT = 10.0

# biggest duration (in seconds) accepted by the network operations: one day
MAX_NETWORK_TIMEOUT = 86400

# each data is sent after its size, written on 4 bytes: the receiver knows where the data ends
NETWORK_SIZE_LENGTH = 4

# maximum size (in bytes) of a data: 1 MB, a bigger one is refused before it is received
MAX_NETWORK_DATA_SIZE = 1048576

# number of connections which can wait to be accepted
MAX_WAITING_CONNECTIONS = 16

# a silent connection is checked by the computer: after 30 seconds of silence, 3 checks are done, one every 10 seconds
NETWORK_KEEPALIVE_DELAY = 30
NETWORK_KEEPALIVE_INTERVAL = 10
NETWORK_KEEPALIVE_COUNT = 3

# results of a try of connection
NETWORK_CONNECTED = "connected"
NETWORK_REFUSED = "refused"
NETWORK_TIMEOUT = "timeout"
NETWORK_UNREACHABLE = "unreachable"
NETWORK_UNKNOWN_HOST = "unknownHost"

# response time of a computer which is not known: a real duration is never negative
UNKNOWN_RESPONSE_TIME = -1.0
