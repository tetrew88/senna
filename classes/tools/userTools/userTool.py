"""extra import"""
import ctypes
import getpass
import hashlib
import os
import platform
import secrets
import unicodedata

"""core imports"""
from globalValues import MAX_PERSON_NAME_LENGTH
from globalValues import MAX_USER_ADDRESS_LENGTH
from globalValues import MAX_USER_NAME_LENGTH
from globalValues import MAX_USER_TOKEN_LENGTH
from globalValues import PAM_HIDDEN_QUESTION
from globalValues import PAM_LIBRARIES
from globalValues import PAM_SERVICES
from globalValues import PAM_SERVICES_FOLDER
from globalValues import PAM_SUCCESS_CODE
from globalValues import PAM_WRONG_PASSWORD_CODE
from globalValues import UNKNOWN_AGE
from globalValues import USER_SESSION_TOKEN_SIZE
from globalValues import WINDOWS_LOGON_NETWORK
from globalValues import WINDOWS_LOGON_PROVIDER
from globalValues import WINDOWS_WRONG_PASSWORD_CODE
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a user tool"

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

class UserTool(Tool):
    """
        class contained all basic information/functinality of a user tool

            (it answers to simple questions about the users: it keeps nothing, and it does not know the accounts, see UserManager)
            (the fingerprints of the passwords are the work of PasswordTool)

            example:
                UserTool.get_system_user_name()                 # "senna"
                UserTool.check_user_name_conformity("tetrew")   # True
                UserTool.get_user_name_key("Tetrew") == UserTool.get_user_name_key("tetrew")   # True

                token = UserTool.create_session_token()
                fingerprint = UserTool.get_token_fingerprint(token)   # the only value to save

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
                    check_user_name_conformity: method used for check if a text can be the name of an account (an empty name is allowed: it is not chosen yet) (return: bool)
                    check_token_conformity: method used for check if a text can be a token (an empty token is allowed: it is not known) (return: bool)
                    check_user_address_conformity: method used for check if a text can be the address of a user (return: bool)
                    check_person_uuid_conformity: method used for check if a text can be the uuid of the person of an account (return: bool)
                    check_age_conformity: method used for check if a value can be the age of a user (return: bool)
                    get_user_name_key: method used for compare two names: "Tetrew" and "tetrew" are the same account (return: str ("" if the name is not conform))
                    create_session_token: method used for create a new token (return: str)
                    get_token_fingerprint: method used for get the fingerprint of a token (return: str ("" if the token is empty or not conform))
                    get_system_user_name: method used for get the name of the user of the computer who executes this program (return: str ("" if it is not known))
                    check_system_password: method used for ask to the computer if a password is the one of the session of this user (return: bool (None if the computer can not check it: PIN code, no password...))
                    check_pam_password: method used by check_system_password on linux and macOS (return: bool (None if PAM can not check it))
                    check_windows_password: method used by check_system_password on windows (return: bool (None if windows can not check it))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserTool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "userTool", toolName: str = "UserTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "UserTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    def check_user_name_conformity(name: str):
        """
            method used for check if a text can be the name of an account (an empty name is allowed: it is not chosen yet)

                return:
                    bool
        """
        nameIsConform = False

        if UserTool.check_attribute_type_conformity(name, str) and len(name) <= MAX_USER_NAME_LENGTH:
            nameIsConform = name == "" or (name.isprintable() and name.strip() == name)

        return nameIsConform

    @staticmethod
    def check_token_conformity(sessionToken: str):
        """
            method used for check if a text can be a token (an empty token is allowed: it is not known)

                return:
                    bool
        """
        return UserTool.check_attribute_type_conformity(sessionToken, str) and len(sessionToken) <= MAX_USER_TOKEN_LENGTH

    @staticmethod
    def check_user_address_conformity(address: str):
        """
            method used for check if a text can be the address of a user

                return:
                    bool
        """
        return UserTool.check_attribute_type_conformity(address, str) and len(address) <= MAX_USER_ADDRESS_LENGTH

    @staticmethod
    def check_person_uuid_conformity(personUuid: str):
        """
            method used for check if a text can be the uuid of the person of an account, "" without person

                return:
                    bool
        """
        return UserTool.check_attribute_type_conformity(personUuid, str) and len(personUuid) <= MAX_PERSON_NAME_LENGTH and (personUuid == "" or personUuid.isprintable())

    @staticmethod
    def check_age_conformity(age: int):
        """
            method used for check if a value can be the age of a user, -1 if it is not known
            (python accepts True as the number 1: it is refused here)

                return:
                    bool
        """
        return UserTool.check_attribute_type_conformity(age, int) and UserTool.check_attribute_type_conformity(age, bool) == False and age >= UNKNOWN_AGE

    """name methods"""
    @staticmethod
    def get_user_name_key(name: str):
        """
            method used for compare two names: "Tetrew" and "tetrew" are the same account

                return:
                    str ("" if the name is not conform)
        """
        key = ""

        if UserTool.check_user_name_conformity(name):
            key = unicodedata.normalize("NFKC", unicodedata.normalize("NFKC", name).casefold())

        return key

    """token methods"""
    @staticmethod
    def create_session_token():
        """
            method used for create a new token

                return:
                    str
        """
        return secrets.token_urlsafe(USER_SESSION_TOKEN_SIZE)

    @staticmethod
    def get_token_fingerprint(sessionToken: str):
        """
            method used for get the fingerprint of a token
            (a token is long and random: this fingerprint does not need to be slow, unlike the one of a password)

                return:
                    str ("" if the token is empty or not conform)
        """
        fingerprint = ""

        if UserTool.check_token_conformity(sessionToken) and sessionToken != "":
            fingerprint = hashlib.sha256(sessionToken.encode(BYTES_ENCODING, "surrogatepass")).hexdigest()

        return fingerprint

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
        userName = UserTool.get_system_user_name()

        # an empty password or a hidden end of text is never sent
        if userName != "" and UserTool.check_attribute_type_conformity(password, str) and password != "" and "\0" not in password:
            try:
                if platform.system() == "Windows":
                    answer = UserTool.check_windows_password(userName, password)
                else:
                    answer = UserTool.check_pam_password(userName, password)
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
