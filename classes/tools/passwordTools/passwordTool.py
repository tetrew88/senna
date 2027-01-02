"""extra import"""
import hashlib
import hmac
import re
import secrets
import unicodedata

"""core imports"""
from globalValues import MAX_PASSWORD_HASH_BLOCKS
from globalValues import MAX_PASSWORD_HASH_COST
from globalValues import MAX_PASSWORD_HASH_MEMORY
from globalValues import MAX_PASSWORD_HASH_PASSES
from globalValues import MAX_PASSWORD_LENGTH
from globalValues import MAX_PIN_LENGTH
from globalValues import MIN_PASSWORD_LENGTH
from globalValues import MIN_PIN_LENGTH
from globalValues import PASSWORD_HASH_BLOCKS
from globalValues import PASSWORD_HASH_COST
from globalValues import PASSWORD_HASH_LENGTH
from globalValues import PASSWORD_HASH_NAME
from globalValues import PASSWORD_HASH_PASSES
from globalValues import PASSWORD_SALT_LENGTH
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of password tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a password tool"

class PasswordTool(Tool):
    """
        class contained all basic information/functinality of a password tool

            (a password is never saved: only its fingerprint is, and nobody can find the password again from it)
            (the fingerprint is slow to compute on purpose, about half a second on a Raspberry Pi: call it in a thread if a window is open)

            example:
                passwordHash = PasswordTool.create_password_hash("my long password")

                PasswordTool.check_password("my long password", passwordHash)   # True
                PasswordTool.check_password("other password", passwordHash)     # False

            heritage:
                MainClass
                Tool

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str)
                    toolName: name of the tool (str)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_password_conformity: method used for check if a text can be the password of an account: from 8 to 128 characters (return: bool)
                    check_password_hash_conformity: method used for check if a text is a fingerprint created by create_password_hash (return: bool)
                    get_password_bytes: method used for get the bytes of a password, the same on all the computers: an accent can be written in two ways (return: bytes (b"" if the text can not be written in bytes))
                    create_password_hash: method used for create the fingerprint of a password: the only value to save (return: str ("" if the password is not conform))
                    check_password: method used for check if a password is the one of a fingerprint (return: bool)
                    is_password_hash_old: method used for know if a fingerprint was created with other values than the current ones: it must be created again at the next login (return: bool (False if the text is not a fingerprint))
                    read_password_hash: method used for read the values of a fingerprint (return: dict ({"cost": int, "blocks": int, "passes": int, "salt": bytes, "result": bytes}, {} if the text is not a fingerprint))
                    create_pin_hash: method used for create the fingerprint of a PIN code: the only value to save (return: str ("" if the PIN code is not conform))
                    check_pin: method used for check if a PIN code is the one of a fingerprint (return: bool)
                    compute_password_hash: method used for compute the fingerprint of a password (slow on purpose) (return: bytes (b"" if it fails: not enough memory...))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PasswordTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PasswordTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PasswordTool)
                    create_text_hash: method used for create the fingerprint of a secret text already checked: a password or a PIN code (return: str ("" if it fails))
                    check_text_hash: method used for check if a secret text already checked is the one of a fingerprint (return: bool)
                    check_pin_conformity: method used for check if a text can be a PIN code: from 4 to 8 digits (return: bool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "passwordTool", toolName: str = "PasswordTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "PasswordTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PasswordTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
                          toolId=toolId,
                          toolType=toolType,
                          toolName=toolName,
                          toolVersion=toolVersion,
                          toolConfig=toolConfig,
                          id=id,
                          readOnly=readOnly,
                          classType=classType,
                          description=description,
                          extraData=extraData,
                          classId=classId,
                          classLevel=classLevel,
                          classCode=classCode,
                          className=className,
                          isActive=isActive,
                          instanceVersion=instanceVersion,
                          classDescription=classDescription,
                          tags=tags,
                          sourceName=sourceName,
                          timeToLive=timeToLive,
                          priority=priority
                          )
        except Exception as error:
            raise error

    ###static methods###
    """check methods"""
    @staticmethod
    def check_password_conformity(password: str):
        """
            method used for check if a text can be the password of an account: from 8 to 128 characters

                return:
                    bool
        """
        passwordIsConform = False

        if PasswordTool.check_attribute_type_conformity(password, str):
            if MIN_PASSWORD_LENGTH <= len(password) <= MAX_PASSWORD_LENGTH:
                passwordIsConform = PasswordTool.get_password_bytes(password) != b""

        return passwordIsConform

    @staticmethod
    def check_password_hash_conformity(passwordHash: str):
        """
            method used for check if a text is a fingerprint created by create_password_hash

                return:
                    bool
        """
        return PasswordTool.read_password_hash(passwordHash) != {}

    @staticmethod
    def check_pin_conformity(pin: str):
        """
            method used for check if a text can be a PIN code: from 4 to 8 digits

                return:
                    bool
        """
        return PasswordTool.check_attribute_type_conformity(pin, str) and MIN_PIN_LENGTH <= len(pin) <= MAX_PIN_LENGTH and pin.isascii() and pin.isdigit()

    """password methods"""
    @staticmethod
    def get_password_bytes(password: str):
        """
            method used for get the bytes of a password, the same on all the computers: an accent can be written in two ways

                return:
                    bytes (b"" if the text can not be written in bytes)
        """
        try:
            passwordBytes = unicodedata.normalize("NFKC", password).encode(BYTES_ENCODING)
        except Exception as error:
            passwordBytes = b""

        return passwordBytes

    @staticmethod
    def create_password_hash(password: str):
        """
            method used for create the fingerprint of a password: the only value to save

                example:
                    "scrypt$15$8$3$<salt>$<fingerprint>"

                return:
                    str ("" if the password is not conform)
        """
        passwordHash = ""

        if PasswordTool.check_password_conformity(password):
            passwordHash = PasswordTool.create_text_hash(password)

        return passwordHash

    @staticmethod
    def check_password(password: str, passwordHash: str):
        """
            method used for check if a password is the one of a fingerprint

                return:
                    bool
        """
        return PasswordTool.check_password_conformity(password) and PasswordTool.check_text_hash(password, passwordHash)

    @staticmethod
    def create_text_hash(text: str):
        """
            method used for create the fingerprint of a secret text already checked: a password or a PIN code

                return:
                    str ("" if it fails)
        """
        textHash = ""
        # different for each text: two users with the same password do not have the same fingerprint
        salt = secrets.token_bytes(PASSWORD_SALT_LENGTH)
        result = PasswordTool.compute_password_hash(text, salt, PASSWORD_HASH_COST, PASSWORD_HASH_BLOCKS, PASSWORD_HASH_PASSES)

        if result != b"":
            textHash = f"{PASSWORD_HASH_NAME}${PASSWORD_HASH_COST}${PASSWORD_HASH_BLOCKS}${PASSWORD_HASH_PASSES}${salt.hex()}${result.hex()}"

        return textHash

    @staticmethod
    def check_text_hash(text: str, textHash: str):
        """
            method used for check if a secret text already checked is the one of a fingerprint

                return:
                    bool
        """
        textIsGood = False
        values = PasswordTool.read_password_hash(textHash)

        if values != {}:
            result = PasswordTool.compute_password_hash(text, values["salt"], values["cost"], values["blocks"], values["passes"])

            # compare_digest: always the same duration, the first different character can not be guessed
            textIsGood = result != b"" and hmac.compare_digest(result, values["result"])

        return textIsGood

    @staticmethod
    def is_password_hash_old(passwordHash: str):
        """
            method used for know if a fingerprint was created with other values than the current ones: it must be created again at the next login

                return:
                    bool (False if the text is not a fingerprint)
        """
        values = PasswordTool.read_password_hash(passwordHash)

        return values != {} and (values["cost"], values["blocks"], values["passes"]) != (PASSWORD_HASH_COST, PASSWORD_HASH_BLOCKS, PASSWORD_HASH_PASSES)

    @staticmethod
    def read_password_hash(passwordHash: str):
        """
            method used for read the values of a fingerprint

                return:
                    dict ({"cost": int, "blocks": int, "passes": int, "salt": bytes, "result": bytes}, {} if the text is not a fingerprint)
        """
        values = {}

        if PasswordTool.check_attribute_type_conformity(passwordHash, str):
            parts = re.fullmatch(rf"{PASSWORD_HASH_NAME}\$([0-9]{{1,2}})\$([0-9]{{1,2}})\$([0-9]{{1,2}})\$([0-9a-f]{{{2 * PASSWORD_SALT_LENGTH}}})\$([0-9a-f]{{{2 * PASSWORD_HASH_LENGTH}}})", passwordHash)

            if parts is not None:
                cost, blocks, passes = int(parts.group(1)), int(parts.group(2)), int(parts.group(3))

                # a modified file can not ask an endless work
                if 1 <= cost <= MAX_PASSWORD_HASH_COST and 1 <= blocks <= MAX_PASSWORD_HASH_BLOCKS and 1 <= passes <= MAX_PASSWORD_HASH_PASSES:
                    values = {"cost": cost, "blocks": blocks, "passes": passes, "salt": bytes.fromhex(parts.group(4)), "result": bytes.fromhex(parts.group(5))}

        return values

    @staticmethod
    def compute_password_hash(password: str, salt: bytes, cost: int, blocks: int, passes: int):
        """
            method used for compute the fingerprint of a password (slow on purpose)

                return:
                    bytes (b"" if it fails: not enough memory...)
        """
        try:
            result = hashlib.scrypt(PasswordTool.get_password_bytes(password), salt=salt, n=2 ** cost, r=blocks, p=passes, maxmem=MAX_PASSWORD_HASH_MEMORY, dklen=PASSWORD_HASH_LENGTH)
        except Exception as error:
            result = b""

        return result

    """pin methods"""
    @staticmethod
    def create_pin_hash(pin: str):
        """
            method used for create the fingerprint of a PIN code: the only value to save

                return:
                    str ("" if the PIN code is not conform)
        """
        pinHash = ""

        if PasswordTool.check_pin_conformity(pin):
            pinHash = PasswordTool.create_text_hash(pin)

        return pinHash

    @staticmethod
    def check_pin(pin: str, pinHash: str):
        """
            method used for check if a PIN code is the one of a fingerprint

                return:
                    bool
        """
        return PasswordTool.check_pin_conformity(pin) and PasswordTool.check_text_hash(pin, pinHash)
