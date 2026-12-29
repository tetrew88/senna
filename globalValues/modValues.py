"""mod values"""
# version of the core: a mod can ask a minimum version
SENNA_VERSION = "1.0.0"

# file which describes a mod, in its folder: name, version, author, description, startFile, sennaVersion, requiredMods
# (its texts, its size and its data folder follow the same rules as an application, see the application values)
MOD_SHEET_FILE_NAME = "mod.json"

# values used when they are not written in the sheet
BASIC_MOD_VERSION = "1.0.0"
BASIC_MOD_START_FILE = "main.py"
BASIC_MOD_SENNA_VERSION = "1.0.0"

# maximum number of mods required by a mod
MAX_REQUIRED_MODS = 100

# log written by senna in the data folder of a mod
MOD_LOG_FILE_NAME = "mod.log"

# file which keeps the mods authorized by the user, in the folder of senna of the user
MOD_AUTHORIZATIONS_FILE_NAME = "modAuthorizations.json"

# beginning of the python name given to the code of a mod: two mods can have files with the same name
MOD_MODULE_PREFIX = "sennaMod_"

# states of a mod
MOD_DISABLED = "disabled"
MOD_ENABLED = "enabled"
MOD_CRASHED = "crashed"
MOD_STATES = [MOD_DISABLED, MOD_ENABLED, MOD_CRASHED]
