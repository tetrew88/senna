"""message values"""
# algorithm used for sign the messages, and number of characters of a signature
MESSAGE_SIGNATURE_ALGORITHM = "sha256"
MESSAGE_SIGNATURE_LENGTH = 64

# size (in bytes) of the secret keys created by the core: a key created is a text of 64 characters
SECRET_KEY_SIZE = 32

# minimum number of characters of a secret key: a short key can be guessed
MIN_SECRET_KEY_LENGTH = 32

# maximum age (in seconds) of a received message: an older one could be an old message sent again by somebody else
# the clocks of two computers never give exactly the same hour: 5 minutes allow a small difference
MAX_MESSAGE_AGE = 300.0
