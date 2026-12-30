"""extra import"""
import getpass

"""core imports"""
from globalValues import MIN_PASSWORD_LENGTH
from globalValues import USER_CONSOLE_TEXTS
from classes.tools.passwordTools.passwordTool import PasswordTool
from classes.tools.userTools.userTool import UserTool
from classes.users.userStorages.encryptedUserStorage import EncryptedUserStorage
from classes.users.userIdentifiers.userManager import UserManager
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user console"
BASIC_CLASS_DESCRIPTION = "class which manages the accounts in a terminal, for a computer without screen"

class UserConsole(MainClass):
    """
        class which manages the accounts in a terminal, for a computer without screen

            used by userLauncher.py, on the computer which keeps the accounts (example: a Raspberry Pi used by ssh)

                python userLauncher.py                    creates the first administrator, then shows the accounts
                python userLauncher.py create             creates an account
                python userLauncher.py password tetrew    gives a new password, for an administrator who has lost it

            the password is asked by the program, it is never written in the command: the commands stay in the history of the terminal

            heritage:
                MainClass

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserConsole)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserConsole)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserConsole)

                actions methods:
                    run: method used by userLauncher.py for execute a command (return: int (exit code of the program, 0: success))
                    create_user: method used for ask the values of an account and create it (return: bool)
                    reset_password: method used for ask a new password and give it to an account (return: bool)

                terminal methods:
                    ask: method used for ask a text to the user (return: str)
                    ask_password: method used for ask a password two times, it is not shown (return: str ("" if it is not conform))
                    ask_system_password: method used for ask the password of the user of the computer, for the first account (return: str ("" if the user wants to choose another one, or if it can not be used))
                    write: method used for write a text in the terminal (return: None)
    """

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "UserConsole", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserConsole", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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

    ###methods###
    """actions methods"""
    def run(self, arguments: list, storagePath: str = ""):
        """
            method used by userLauncher.py for execute a command
            (storagePath: "" for the usual accounts)

                return:
                    int (exit code of the program, 0: success)
        """
        success = False
        storage = EncryptedUserStorage(storagePath=storagePath or EncryptedUserStorage.get_users_path())
        manager = UserManager(readOnly=False)

        if (storage.open() and manager.open(storage)) == False:
            self.write("unavailable")
        elif manager.has_users() == False:
            self.write("firstUser")
            success = self.create_user(manager, True)
        elif arguments == []:
            success = True
        elif arguments == ["create"]:
            success = self.create_user(manager, False)
        elif len(arguments) == 2 and arguments[0] == "password":
            success = self.reset_password(manager, arguments[1])
        else:
            self.write("help")

        if success:
            for user in manager.get_users():
                self.write("user", user.userName, user.userCategory)

        return int(success == False)

    def create_user(self, manager: UserManager, isFirst: bool):
        """
            method used for ask the values of an account and create it

                return:
                    bool
        """
        success = False
        name = UserTool.get_system_user_name()
        password = ""

        if isFirst:
            password = self.ask_system_password(manager, name)

        if password == "":
            name = self.ask("name").strip()

        if isFirst:
            password = password or self.ask_password()
            success = password != "" and manager.create_first_administrator(name, password)
        else:
            category = self.ask("category", ", ".join(manager.get_categories())).strip()
            password = self.ask_password()
            success = password != "" and manager.create_user(name, password, category)

        if success == False:
            self.write("failed")

        return success

    def reset_password(self, manager: UserManager, userName: str):
        """
            method used for ask a new password and give it to an account

                return:
                    bool
        """
        password = self.ask_password()
        success = password != "" and manager.reset_password(userName, password)

        if success == False:
            self.write("failed")

        return success

    """terminal methods"""
    def ask(self, name: str, *values):
        """
            method used for ask a text to the user

                return:
                    str
        """
        return input(USER_CONSOLE_TEXTS[name].format(*values))

    def ask_system_password(self, manager: UserManager, userName: str):
        """
            method used for ask the password of the user of the computer, for the first account

                return:
                    str ("" if the user wants to choose another one, or if it can not be used)
        """
        password = getpass.getpass(USER_CONSOLE_TEXTS["systemPassword"].format(userName))

        if password != "" and (PasswordTool.check_password_conformity(password) == False or manager.check_system_password(password) is not True):
            self.write("systemFailed")
            password = ""

        return password

    def ask_password(self):
        """
            method used for ask a password two times, it is not shown

                return:
                    str ("" if it is not conform)
        """
        password = getpass.getpass(USER_CONSOLE_TEXTS["password"].format(MIN_PASSWORD_LENGTH))

        if PasswordTool.check_password_conformity(password) == False or getpass.getpass(USER_CONSOLE_TEXTS["passwordAgain"]) != password:
            self.write("badPassword")
            password = ""

        return password

    def write(self, name: str, *values):
        """
            method used for write a text in the terminal

                return:
                    None
        """
        print(USER_CONSOLE_TEXTS[name].format(*values))
