"""network client values"""
# duration (in seconds) before a new try when the server does not answer or when the connection is lost: it is doubled at each try, up to the maximum
NETWORK_CLIENT_FIRST_DELAY = 1.0
NETWORK_CLIENT_MAX_DELAY = 30.0

# duration (in seconds) between two looks at the connection when a program waits for it
NETWORK_CLIENT_CHECK_INTERVAL = 0.05

# maximum duration (in seconds) given to the message in progress for end when a network client is stopped
NETWORK_CLIENT_STOP_TIMEOUT = 15

# a message signed before the start of the client is refused, with a small margin (in seconds) for the clocks
NETWORK_CLIENT_START_MARGIN = 1.0
