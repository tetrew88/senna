"""extra import"""
import ctypes
import os
import platform
import re
import secrets
import tempfile
from pathlib import Path

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

"""core imports"""
from globalValues import MAX_SECRET_KEY_FILE_SIZE
from globalValues import OTHER_USERS_PERMISSIONS_MASK
from globalValues import SECRET_KEY_DIRECTORY_NAME
from globalValues import SECRET_KEY_DIRECTORY_PERMISSIONS
from globalValues import SECRET_KEY_FILE_NAME
from globalValues import SECRET_KEY_FILE_PERMISSIONS
from globalValues import SECRET_KEY_FINGERPRINT_GROUP
from globalValues import SECRET_KEY_FINGERPRINT_LENGTH
from globalValues import SECRET_KEY_FINGERPRINT_PURPOSE
from globalValues import SECRET_KEY_SIZE
from globalValues import TEXT_BOM
from globalValues import WINDOWS_FILE_OBJECT
from globalValues import WINDOWS_OWNER_INFORMATION
from globalValues import WINDOWS_PERMISSIONS_INFORMATION
from globalValues import WINDOWS_PROTECTED_PERMISSIONS_INFORMATION
from globalValues import WINDOWS_TOKEN_QUERY
from globalValues import WINDOWS_TOKEN_USER
from globalValues import WINDOWS_TRUSTED_ACCOUNTS
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.fileTools.bytesFileTool import BytesFileTool
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of secret key tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a secret key tool"

class SecretKeyTool(Tool):
    """
        class contained all basic information/functionality of a secret key tool:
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
                    toolType: category/type of the tool (str: secretKeyTool)
                    toolName: name of the tool (str: SecretKeyTool)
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

            (the secret key is never kept by the tool, and it is never in an event, in an error or in a log)
            (filePath: if it is not given, the methods use the common place, the same for all the programs of the user: see get_secret_key_file_path)
            (the common place depends on the user: all the programs of a computer must be started by the same user, or receive the same filePath)

            example, start of a program:
                secretKey = SecretKeyTool.read_secret_key()

                if secretKey == "":
                    print("no secret key on this computer")

            example, first computer:
                SecretKeyTool.save_secret_key(SecretKeyTool.create_secret_key())

                then copy the file on the other computers, and compare their fingerprints:
                    print(SecretKeyTool.get_secret_key_fingerprint(SecretKeyTool.read_secret_key()))

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: SecretKeyTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: SecretKeyTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: SecretKeyTool)

                    check methods:
                        check_secret_key_conformity: method used for check if a value can be a secret key (return: bool)
                        is_secret_key_file_protected: method used for check if only the user (and the administrators) can read a secret key file (return: bool)

                    key methods:
                        create_secret_key: method used for create a new secret key, it is not saved (return: str)
                        get_secret_key_fingerprint: method used for get a short code which allows to recognize a secret key without show it (return: str ("" if the secret key is not conform))

                    place methods:
                        get_secret_key_directory: method used for get the folder of the secret key, the same for all the programs of the user (return: str ("" if it is unknown))
                        get_secret_key_file_path: method used for get the path of the secret key file, the same for all the programs of the user (return: str ("" if it is unknown))

                    file methods:
                        clean_secret_key: method used for remove what a text editor can add around a secret key (return: str)
                        read_secret_key: method used for read the secret key of a file (return: str ("" if there is no conform secret key))
                        save_secret_key: method used for save a secret key in a protected file (return: bool)
                        create_secret_key_directory: method used for create the folder of the secret key (return: bool)
                        put_file_in_place: method used for give its final name to a file already written (return: bool)
                        protect_secret_key_file: method used for forbid a secret key file to the other users (return: bool)

                    windows methods (Windows does not use the permissions of Linux and macOS):
                        load_windows_libraries: method used for load the security functions of Windows (return: tuple)
                        get_windows_user: method used for get the identifier of the current user (return: str ("" if it is unknown))
                        get_windows_permissions: method used for read who can use a file (return: str ("" if it is unknown))
                        set_windows_permissions: method used for choose who can use a file (return: bool)
                        check_windows_permissions: method used for check that a text of permissions only allows the user and the administrators (return: bool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "secretKeyTool", toolName: str = "SecretKeyTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "SecretKeyTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SecretKeyTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    def check_secret_key_conformity(secretKey: str):
        """
            method used for check if a value can be a secret key: a text of 32 characters or more

                return:
                    bool
        """
        return EncryptionTool.check_secret_key_conformity(secretKey)

    @staticmethod
    def is_secret_key_file_protected(filePath: str = None):
        """
            method used for check if only the user can read a secret key file
            (the administrators of the computer can always read all the files)

                return:
                    bool (False if the file is not found)
        """
        fileIsProtected = False

        if filePath is None:
            filePath = SecretKeyTool.get_secret_key_file_path()

        if FileTool.file_exists(filePath):
            try:
                if platform.system() == "Windows":
                    fileIsProtected = SecretKeyTool.check_windows_permissions(SecretKeyTool.get_windows_permissions(filePath), SecretKeyTool.get_windows_user())
                else:
                    informations = os.stat(filePath)

                    # st_uid: number of the owner of the file, 0 is the administrator
                    if informations.st_uid in (os.getuid(), 0):
                        fileIsProtected = informations.st_mode & OTHER_USERS_PERMISSIONS_MASK == 0
            except Exception as error:
                fileIsProtected = False

        return fileIsProtected

    """key methods"""
    @staticmethod
    def create_secret_key():
        """
            method used for create a new secret key, it is not saved: see save_secret_key

                return:
                    str (64 characters)
        """
        # secrets: random values which can not be guessed, random is not made for that
        return secrets.token_hex(SECRET_KEY_SIZE)

    @staticmethod
    def get_secret_key_fingerprint(secretKey: str):
        """
            method used for get a short code which allows to recognize a secret key without show it
                - the same secret key always gives the same fingerprint: two computers with the same one have the same secret key
                - the secret key can not be found again from its fingerprint

                example:
                    SecretKeyTool.get_secret_key_fingerprint(secretKey) -> "3F2A-91BC-04D7-E85C"

                return:
                    str ("" if the secret key is not conform)
        """
        fingerprint = ""

        if SecretKeyTool.check_secret_key_conformity(secretKey):
            try:
                creator = HKDF(algorithm=hashes.SHA256(), length=SECRET_KEY_FINGERPRINT_LENGTH, salt=None, info=SECRET_KEY_FINGERPRINT_PURPOSE)
                text = creator.derive(secretKey.encode(BYTES_ENCODING)).hex().upper()

                # groups of 4 characters: easier to compare on two screens
                groups = [text[position:position + SECRET_KEY_FINGERPRINT_GROUP] for position in range(0, len(text), SECRET_KEY_FINGERPRINT_GROUP)]
                fingerprint = "-".join(groups)
            except Exception as error:
                fingerprint = ""

        return fingerprint

    """place methods"""
    @staticmethod
    def get_secret_key_directory():
        """
            method used for get the folder of the secret key: ".senna", in the home folder of the user
            (the same for all the programs of the user, and never in the folder of the code: the secret key can not be sent on GitHub)

                examples:
                    Windows: C:\\Users\\name\\.senna
                    Raspberry Pi: /home/name/.senna

                return:
                    str ("" if the home folder is unknown)
        """
        directory = ""

        try:
            directory = str(Path.home() / SECRET_KEY_DIRECTORY_NAME)
        except Exception as error:
            directory = ""

        return directory

    @staticmethod
    def get_secret_key_file_path():
        """
            method used for get the path of the secret key file, the same for all the programs of the user

                return:
                    str ("" if the home folder is unknown)
        """
        filePath = ""
        directory = SecretKeyTool.get_secret_key_directory()

        if directory != "":
            filePath = str(Path(directory) / SECRET_KEY_FILE_NAME)

        return filePath

    """file methods"""
    @staticmethod
    def clean_secret_key(text: str):
        """
            method used for remove what a text editor can add around a secret key: spaces, ends of line, invisible mark of Windows

                return:
                    str
        """
        return text.removeprefix(TEXT_BOM).strip()

    @staticmethod
    def read_secret_key(filePath: str = None):
        """
            method used for read the secret key of a file
            (the reading works even if the file is not protected: see is_secret_key_file_protected)

                return:
                    str ("" if the file is not found, or if it does not contain a conform secret key)
        """
        secretKey = ""

        if filePath is None:
            filePath = SecretKeyTool.get_secret_key_file_path()

        # -1: file not found
        if 0 <= FileTool.get_file_size(filePath) <= MAX_SECRET_KEY_FILE_SIZE:
            content = BytesFileTool.read_bytes_file(filePath)

            if SecretKeyTool.check_attribute_type_conformity(content, bytes):
                try:
                    text = SecretKeyTool.clean_secret_key(content.decode(BYTES_ENCODING))

                    if SecretKeyTool.check_secret_key_conformity(text):
                        secretKey = text
                except Exception as error:
                    secretKey = ""

        return secretKey

    @staticmethod
    def save_secret_key(secretKey: str, filePath: str = None, overwrite: bool = False):
        """
            method used for save a secret key in a file that the other users can not read
                - an existing file is only replaced if overwrite is True: without the old secret key, the files encrypted with it can not be read anymore
                - if two programs save a key at the same time, only the first one succeeds: read the file after a failure
                - if the disk can not protect the file (some usb keys), nothing is saved

            (the folder of the file is created if it does not exist, but not the folders above it)

                return:
                    bool
        """
        success = False
        temporaryPath = ""

        if filePath is None:
            filePath = SecretKeyTool.get_secret_key_file_path()

        if (SecretKeyTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != ""
                and SecretKeyTool.check_attribute_type_conformity(overwrite, bool)
                and SecretKeyTool.check_secret_key_conformity(secretKey)):
            # a secret key which starts or ends with a space would be different after its reading
            if SecretKeyTool.clean_secret_key(secretKey) == secretKey and len(secretKey.encode(BYTES_ENCODING)) <= MAX_SECRET_KEY_FILE_SIZE:
                try:
                    SecretKeyTool.create_secret_key_directory(str(Path(filePath).parent))

                    # the file is written and protected under another name: nobody can see it before it is ready
                    fileNumber, temporaryPath = tempfile.mkstemp(dir=Path(filePath).parent)
                    os.close(fileNumber)

                    # protected when it is still empty: the secret key is never readable by the other users
                    if SecretKeyTool.protect_secret_key_file(temporaryPath):
                        # written in the protected file itself: write_bytes_file would create another one, without the protection
                        with Path(temporaryPath).open("wb") as fileHandle:
                            fileHandle.write(secretKey.encode(BYTES_ENCODING))

                        success = SecretKeyTool.put_file_in_place(temporaryPath, filePath, overwrite)
                except Exception as error:
                    success = False

                # after a failure, no file with the secret key stays on the disk
                if FileTool.file_exists(temporaryPath):
                    FileTool.delete_file(temporaryPath)

        return success

    @staticmethod
    def create_secret_key_directory(directory: str = None):
        """
            method used for create the folder of the secret key, forbidden to the other users
            (the permissions of an existing folder are not changed)

                return:
                    bool (True if the folder exists)
        """
        success = False

        if directory is None:
            directory = SecretKeyTool.get_secret_key_directory()

        if SecretKeyTool.check_attribute_type_conformity(directory, str) and directory.strip() != "":
            try:
                Path(directory).mkdir(mode=SECRET_KEY_DIRECTORY_PERMISSIONS, exist_ok=True)
                success = True
            except Exception as error:
                success = False

        return success

    @staticmethod
    def put_file_in_place(temporaryPath: str, filePath: str, overwrite: bool = False):
        """
            method used for give its final name to a file already written, in only one step: a file cut in the middle is never visible

                return:
                    bool (False if the final file exists and overwrite is False)
        """
        success = False

        try:
            if overwrite:
                os.replace(temporaryPath, filePath)
            elif platform.system() == "Windows":
                # on Windows, rename refuses to replace a file
                os.rename(temporaryPath, filePath)
            else:
                # on Linux and macOS, rename replaces the file: link refuses it, it gives a second name to the file
                os.link(temporaryPath, filePath)
                os.unlink(temporaryPath)

            success = True
        except Exception as error:
            success = False

        return success

    @staticmethod
    def protect_secret_key_file(filePath: str = None):
        """
            method used for forbid a secret key file to the other users (example: after a copy from another computer)

                return:
                    bool (True if the file is protected)
        """
        success = False

        if filePath is None:
            filePath = SecretKeyTool.get_secret_key_file_path()

        if FileTool.file_exists(filePath):
            try:
                if platform.system() == "Windows":
                    SecretKeyTool.set_windows_permissions(filePath, SecretKeyTool.get_windows_user())
                else:
                    os.chmod(filePath, SECRET_KEY_FILE_PERMISSIONS)

                # some disks accept the change and do nothing: only the check is a proof
                success = SecretKeyTool.is_secret_key_file_protected(filePath)
            except Exception as error:
                success = False

        return success

    """windows methods"""
    @staticmethod
    def load_windows_libraries():
        """
            method used for load the security functions of Windows
            (python does not contain them: ctypes allows to call the functions written by Microsoft)

                return:
                    tuple (advapi32: functions of the permissions, kernel32: functions of the programs and of the memory)
        """
        advapi32 = ctypes.WinDLL("advapi32", use_last_error=True)
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

        # types awaited by the functions, c_void_p is an address in the memory: without them, the addresses would be cut
        kernel32.GetCurrentProcess.restype = ctypes.c_void_p
        kernel32.CloseHandle.argtypes = [ctypes.c_void_p]
        kernel32.LocalFree.argtypes = [ctypes.c_void_p]
        kernel32.LocalFree.restype = ctypes.c_void_p
        advapi32.OpenProcessToken.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_void_p]
        advapi32.GetTokenInformation.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_uint32, ctypes.c_void_p]
        advapi32.ConvertSidToStringSidW.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        advapi32.GetNamedSecurityInfoW.argtypes = [ctypes.c_wchar_p, ctypes.c_int, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
        advapi32.GetNamedSecurityInfoW.restype = ctypes.c_uint32
        advapi32.ConvertSecurityDescriptorToStringSecurityDescriptorW.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_void_p]
        advapi32.ConvertStringSecurityDescriptorToSecurityDescriptorW.argtypes = [ctypes.c_wchar_p, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_void_p]
        advapi32.SetFileSecurityW.argtypes = [ctypes.c_wchar_p, ctypes.c_uint32, ctypes.c_void_p]

        return advapi32, kernel32

    @staticmethod
    def get_windows_user():
        """
            method used for get the identifier of the current user: "S-1-5-21-..."
            (the name of the user is not used: it can be changed, and it can exist two times on a network)

                return:
                    str ("" if it is unknown)
        """
        user = ""

        try:
            advapi32, kernel32 = SecretKeyTool.load_windows_libraries()

            # token: identity card of the current program
            token = ctypes.c_void_p()

            if advapi32.OpenProcessToken(kernel32.GetCurrentProcess(), WINDOWS_TOKEN_QUERY, ctypes.byref(token)):
                try:
                    # first call: Windows gives the size of the answer, second call: it writes the answer
                    size = ctypes.c_uint32()
                    advapi32.GetTokenInformation(token, WINDOWS_TOKEN_USER, None, 0, ctypes.byref(size))
                    answer = ctypes.create_string_buffer(size.value)

                    if advapi32.GetTokenInformation(token, WINDOWS_TOKEN_USER, answer, size, ctypes.byref(size)):
                        # the answer starts with the address of the identifier
                        identifier = ctypes.c_void_p.from_buffer(answer)
                        text = ctypes.c_wchar_p()

                        if advapi32.ConvertSidToStringSidW(identifier, ctypes.byref(text)):
                            user = text.value
                            kernel32.LocalFree(text)
                finally:
                    kernel32.CloseHandle(token)
        except Exception as error:
            user = ""

        return user

    @staticmethod
    def get_windows_permissions(filePath: str):
        """
            method used for read who can use a file, in the text format of Windows

                example:
                    "O:S-1-5-21-...D:P(A;;FA;;;SY)(A;;FA;;;S-1-5-21-...)"
                        O: owner of the file
                        D: list of the permissions, one between each parentheses: (A: allowed; ; FA: all the actions; ; ; account)

                return:
                    str ("" if they are unknown)
        """
        permissions = ""

        try:
            advapi32, kernel32 = SecretKeyTool.load_windows_libraries()
            wantedInformations = WINDOWS_OWNER_INFORMATION | WINDOWS_PERMISSIONS_INFORMATION
            descriptor = ctypes.c_void_p()

            # 0: success
            if advapi32.GetNamedSecurityInfoW(filePath, WINDOWS_FILE_OBJECT, wantedInformations, None, None, None, None, ctypes.byref(descriptor)) == 0:
                try:
                    text = ctypes.c_wchar_p()

                    # 1: version of the text format
                    if advapi32.ConvertSecurityDescriptorToStringSecurityDescriptorW(descriptor, 1, wantedInformations, ctypes.byref(text), None):
                        permissions = text.value
                        kernel32.LocalFree(text)
                finally:
                    kernel32.LocalFree(descriptor)
        except Exception as error:
            permissions = ""

        return permissions

    @staticmethod
    def set_windows_permissions(filePath: str, user: str):
        """
            method used for allow a file only to a user, to the system and to the administrators
            (user: identifier given by get_windows_user)

                return:
                    bool
        """
        success = False

        if SecretKeyTool.check_attribute_type_conformity(user, str) and user != "":
            try:
                advapi32, kernel32 = SecretKeyTool.load_windows_libraries()

                # P: the permissions of the folder are not added to the ones of the file
                permissions = f"D:P(A;;FA;;;SY)(A;;FA;;;BA)(A;;FA;;;{user})"
                descriptor = ctypes.c_void_p()

                if advapi32.ConvertStringSecurityDescriptorToSecurityDescriptorW(permissions, 1, ctypes.byref(descriptor), None):
                    try:
                        success = bool(advapi32.SetFileSecurityW(filePath, WINDOWS_PERMISSIONS_INFORMATION | WINDOWS_PROTECTED_PERMISSIONS_INFORMATION, descriptor))
                    finally:
                        kernel32.LocalFree(descriptor)
            except Exception as error:
                success = False

        return success

    @staticmethod
    def check_windows_permissions(permissions: str, user: str):
        """
            method used for check that a text of permissions only allows the user, the system and the administrators
            (permissions: text given by get_windows_permissions, user: identifier given by get_windows_user)

                return:
                    bool (False if something is not understood: the file is then considered as not protected)
        """
        permissionsAreGood = False

        if (SecretKeyTool.check_attribute_type_conformity(permissions, str)
                and SecretKeyTool.check_attribute_type_conformity(user, str) and user != ""):
            trustedAccounts = [*WINDOWS_TRUSTED_ACCOUNTS, user]
            parts = re.fullmatch(r"O:(.+?)D:([A-Z]*)((?:\([^()]*\))+)", permissions)

            # without list of permissions, everybody can read the file: the text does not match
            if parts is not None and parts.group(1) in trustedAccounts:
                permissionsAreGood = True

                for permission in re.findall(r"\(([^()]*)\)", parts.group(3)):
                    # (type; options; actions; object; object; account), D: denied, it allows nothing
                    fields = permission.split(";")

                    if fields[0] != "D" and fields[-1] not in trustedAccounts:
                        permissionsAreGood = False

        return permissionsAreGood
