"""secret key values"""
# folder and file which contain the secret key, in the home folder of the user: the same place for all the programs of a computer, never in the folder of the code
SECRET_KEY_DIRECTORY_NAME = ".senna"
SECRET_KEY_FILE_NAME = "secret.key"

# maximum size (in bytes) of a secret key file: a bigger file is not a secret key, it is not read
MAX_SECRET_KEY_FILE_SIZE = 4096

# size (in bytes) of the fingerprint of a secret key, and number of characters of its groups: 3F2A-91BC-04D7-E85C
SECRET_KEY_FINGERPRINT_LENGTH = 8
SECRET_KEY_FINGERPRINT_GROUP = 4

# text mixed with the secret key: the fingerprint is never a part of a key used for encrypt or sign
SECRET_KEY_FINGERPRINT_PURPOSE = b"senna fingerprint"

# permissions (Linux and macOS): only the user can read and write the file, and open its folder
SECRET_KEY_FILE_PERMISSIONS = 0o600
SECRET_KEY_DIRECTORY_PERMISSIONS = 0o700

# keep only the permissions given to the other users (Linux and macOS)
OTHER_USERS_PERMISSIONS_MASK = 0o077

# short names given by Windows to the accounts which can always read all the files: system, administrators, first administrator
# OW (owner): the user who has created the file
WINDOWS_TRUSTED_ACCOUNTS = ["SY", "BA", "LA", "OW"]

# numbers awaited by the security functions of Windows
WINDOWS_TOKEN_QUERY = 0x0008
WINDOWS_TOKEN_USER = 1
WINDOWS_FILE_OBJECT = 1
WINDOWS_OWNER_INFORMATION = 0x00000001
WINDOWS_PERMISSIONS_INFORMATION = 0x00000004
WINDOWS_PROTECTED_PERMISSIONS_INFORMATION = 0x80000000
