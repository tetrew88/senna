"""encryption values"""
# first bytes of an encrypted data: they say that senna encrypted it, and with which method (another number for another method)
ENCRYPTION_MARK = b"SEN1"

# size (in bytes) of the random number used only once, written at the beginning of each encrypted data
ENCRYPTION_NONCE_LENGTH = 12

# size (in bytes) of the proof written at the end of each encrypted data: it shows if something was changed
ENCRYPTION_TAG_LENGTH = 16

# size (in bytes) of the key used for encrypt, created from the secret key
ENCRYPTION_KEY_LENGTH = 32

# text mixed with the secret key: the key which encrypts is never the key which signs the messages
ENCRYPTION_KEY_PURPOSE = b"senna encryption"
