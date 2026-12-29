"""extra import"""
import ctypes
import getpass
import hashlib
import hmac
import os
import platform
import re
import secrets
import unicodedata

"""core imports"""
from globalValues import MAX_PASSWORD_HASH_BLOCKS
from globalValues import MAX_PASSWORD_HASH_COST
from globalValues import MAX_PASSWORD_HASH_MEMORY
from globalValues import MAX_PASSWORD_HASH_PASSES
from globalValues import MAX_PASSWORD_LENGTH
from globalValues import MIN_PASSWORD_LENGTH
from globalValues import PAM_HIDDEN_QUESTION
from globalValues import PAM_LIBRARIES
from globalValues import PAM_SERVICES
from globalValues import PAM_SERVICES_FOLDER
from globalValues import PAM_SUCCESS_CODE
from globalValues import PAM_WRONG_PASSWORD_CODE
from globalValues import PASSWORD_HASH_BLOCKS
from globalValues import PASSWORD_HASH_COST
from globalValues import PASSWORD_HASH_LENGTH
from globalValues import PASSWORD_HASH_NAME
from globalValues import PASSWORD_HASH_PASSES
from globalValues import PASSWORD_SALT_LENGTH
from globalValues import WINDOWS_LOGON_NETWORK
from globalValues import WINDOWS_LOGON_PROVIDER
from globalValues import WINDOWS_WRONG_PASSWORD_CODE
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of password tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a password tool"

class PamMessage(ctypes.Structure):
    """question asked by PAM, the system of passwords of linux and macOS"""
    _fields_ = [("kind", ctypes.c_int), ("text", ctypes.c_char_p)]

class PamAnswer(ctypes.Structure):
    """answer to a question of PAM: PAM erases it itself"""
    _fields_ = [("text", ctypes.c_void_p), ("code", ctypes.c_int)]

# method called by PAM when it asks the password
PAM_METHOD = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.POINTER(PamMessage)), ctypes.POINTER(ctypes.POINTER(PamAnswer)), ctypes.c_void_p)

class PamConversation(ctypes.Structure):
    """method given to PAM"""
    _fields_ = [("method", PAM_METHOD), ("data", ctypes.c_void_p)]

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
                    compute_password_hash: method used for compute the fingerprint of a password (slow on purpose) (return: bytes (b"" if it fails: not enough memory...))
                    get_system_user_name: method used for get the name of the user of the computer who executes this program (return: str ("" if it is not known))
                    check_system_password: method used for ask to the computer if a password is the one of the session of this user (return: bool (None if the computer can not check it: PIN code, no password...))
                    check_pam_password: method used by check_system_password on linux and macOS (return: bool (None if PAM can not check it))
                    check_windows_password: method used by check_system_password on windows (return: bool (None if windows can not check it))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PasswordTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PasswordTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PasswordTool)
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
            # different for each password: two users with the same password do not have the same fingerprint
            salt = secrets.token_bytes(PASSWORD_SALT_LENGTH)
            result = PasswordTool.compute_password_hash(password, salt, PASSWORD_HASH_COST, PASSWORD_HASH_BLOCKS, PASSWORD_HASH_PASSES)

            if result != b"":
                passwordHash = f"{PASSWORD_HASH_NAME}${PASSWORD_HASH_COST}${PASSWORD_HASH_BLOCKS}${PASSWORD_HASH_PASSES}${salt.hex()}${result.hex()}"

        return passwordHash

    @staticmethod
    def check_password(password: str, passwordHash: str):
        """
            method used for check if a password is the one of a fingerprint

                return:
                    bool
        """
        passwordIsGood = False
        values = PasswordTool.read_password_hash(passwordHash)

        if values != {} and PasswordTool.check_password_conformity(password):
            result = PasswordTool.compute_password_hash(password, values["salt"], values["cost"], values["blocks"], values["passes"])

            # compare_digest: always the same duration, the first different character can not be guessed
            passwordIsGood = result != b"" and hmac.compare_digest(result, values["result"])

        return passwordIsGood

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

    """system password methods"""
    @staticmethod
    def get_system_user_name():
        """
            method used for get the name of the user of the computer who executes this program

                return:
                    str ("" if it is not known)
        """
        name = ""

        try:
            if platform.system() == "Windows":
                name = getpass.getuser()
            else:
                # the variables of the terminal could give another name
                import pwd
                name = pwd.getpwuid(os.getuid()).pw_name
        except Exception as error:
            name = ""

        return name

    @staticmethod
    def check_system_password(password: str):
        """
            method used for ask to the computer if a password is the one of the session of this user
            (the computer never gives this password, it only checks it. The answer can take a few seconds: call it in a thread if a window is open)

                return:
                    bool (None if the computer can not check it: PIN code, no password...)
        """
        answer = None
        userName = PasswordTool.get_system_user_name()

        # an empty password or a hidden end of text is never sent
        if userName != "" and PasswordTool.check_attribute_type_conformity(password, str) and password != "" and "\0" not in password:
            try:
                if platform.system() == "Windows":
                    answer = PasswordTool.check_windows_password(userName, password)
                else:
                    answer = PasswordTool.check_pam_password(userName, password)
            except Exception as error:
                answer = None

        return answer

    @staticmethod
    def check_pam_password(userName: str, password: str):
        """
            method used by check_system_password on linux and macOS

                return:
                    bool (None if PAM can not check it)
        """
        answer = None
        pam = None
        services = [name for name in PAM_SERVICES if os.path.isfile(os.path.join(PAM_SERVICES_FOLDER, name))]
        passwordBytes = password.encode()

        for path in PAM_LIBRARIES:
            if pam is None:
                try:
                    pam = ctypes.CDLL(path)
                except OSError:
                    pam = None

        if pam is not None and services != []:
            # memory given to PAM: it must come from the library of the system, because PAM frees it
            system = ctypes.CDLL(None)
            system.calloc.restype = ctypes.c_void_p
            system.calloc.argtypes = [ctypes.c_size_t, ctypes.c_size_t]
            pam.pam_start.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.POINTER(PamConversation), ctypes.POINTER(ctypes.c_void_p)]
            pam.pam_authenticate.argtypes = [ctypes.c_void_p, ctypes.c_int]
            pam.pam_end.argtypes = [ctypes.c_void_p, ctypes.c_int]

            def answer_pam(count, messages, answers, data):
                """method called by PAM: only a hidden question receives the password"""
                memory = system.calloc(count, ctypes.sizeof(PamAnswer))
                answers[0] = ctypes.cast(memory, ctypes.POINTER(PamAnswer))

                for index in range(count):
                    if messages[index].contents.kind == PAM_HIDDEN_QUESTION:
                        text = system.calloc(len(passwordBytes) + 1, 1)
                        ctypes.memmove(text, passwordBytes, len(passwordBytes))
                        answers[0][index].text = text

                return PAM_SUCCESS_CODE

            handle = ctypes.c_void_p()
            # kept in a variable: PAM uses it until pam_end
            conversation = PamConversation(PAM_METHOD(answer_pam), None)

            if pam.pam_start(services[0].encode(), userName.encode(), ctypes.byref(conversation), ctypes.byref(handle)) == PAM_SUCCESS_CODE:
                code = pam.pam_authenticate(handle, 0)
                pam.pam_end(handle, code)

                if code in [PAM_SUCCESS_CODE, PAM_WRONG_PASSWORD_CODE]:
                    answer = code == PAM_SUCCESS_CODE

        return answer

    @staticmethod
    def check_windows_password(userName: str, password: str):
        """
            method used by check_system_password on windows
            (a PIN code is not a password: windows refuses it)

                return:
                    bool (None if windows can not check it)
        """
        answer = None
        token = ctypes.c_void_p()
        security = ctypes.WinDLL("advapi32", use_last_error=True)
        security.LogonUserW.argtypes = [ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.POINTER(ctypes.c_void_p)]

        # ".": the accounts of this computer
        if security.LogonUserW(userName, os.environ.get("USERDOMAIN", "."), password, WINDOWS_LOGON_NETWORK, WINDOWS_LOGON_PROVIDER, ctypes.byref(token)):
            system = ctypes.WinDLL("kernel32")
            system.CloseHandle.argtypes = [ctypes.c_void_p]
            system.CloseHandle(token)
            answer = True
        elif ctypes.get_last_error() == WINDOWS_WRONG_PASSWORD_CODE:
            answer = False

        return answer
