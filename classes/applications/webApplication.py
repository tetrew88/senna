"""extra import"""
import json
import os

"""core imports"""
from globalValues import APPLICATION_DATA_FOLDER_NAME
from globalValues import APPLICATION_LOG_FILE_NAME
from globalValues import APPLICATION_REFUSED_CODE
from globalValues import APPLICATION_RUNNING_FILE_NAME
from globalValues import APPLICATION_SUCCESS_CODE
from globalValues import BASIC_APPLICATION_START_FILE
from globalValues import BASIC_APPLICATION_VERSION
from globalValues import BYTES_ENCODING
from globalValues import GRAPHIC_THEME_FILE_NAME
from globalValues import HOME_APPLICATIONS_FOLDER_NAME
from globalValues import HOME_FOLDER_NAME
from globalValues import INTERFACE_CHOICES_FILE_NAME
from globalValues import SENNA_USER_FOLDER_NAME
from globalValues import USERS_FOLDER_NAME
from globalValues import WEB_CERTIFICATE_FILE_NAME
from globalValues import WEB_FOLDER_NAME
from globalValues import WEB_PASSWORD_FILE_NAME
from globalValues import WEB_PORT
from classes.applications.application import *
from classes.applications.web.webServer import WebServer
from classes.graphics.graphicTheme import GraphicTheme
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.networkTools.networkTool import NetworkTool
from classes.tools.processTools.processTool import ProcessTool
from classes.tools.webTools.webTool import WebTool
from classes.users.userIdentifiers.userManager import UserManager

"""basic values"""
BASIC_DESCRIPTION = "instance of web application"
BASIC_CLASS_DESCRIPTION = "application which shows the other applications in the browsers of the house"

class WebApplication(Application):
    """
        application which shows the other applications in the browsers of the house:

            the user opens it with webLauncher.py:
                python webLauncher.py              only on this computer
                python webLauncher.py --house      on all the computers and phones of the house, with https

            the visitors see the applications of the home page (folder .senna/applications) which are authorized, and only those with a window
            the data folder (.senna/web/data) contains the fingerprint of the password, and the certificate

            another program can use it in the same way: homeAutomationSystem shows its applications with a daughter of this class

            heritage:
                MainClass
                Application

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

                applicationDirectory: str
                applicationName: str
                applicationVersion: str
                applicationAuthor: str
                applicationDescription: str
                applicationStartFile: str
                applicationStartsWithSenna: bool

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

                web application informations (values of the sheet, see ApplicationTool):
                    applicationDirectory: folder of the application (str) (readonly)
                    applicationName: name of the application (str)
                    applicationVersion: version of the application (str)
                    applicationAuthor: author of the application (str)
                    applicationDescription: what the application does (str)
                    applicationStartFile: python file started, from the folder of the application (str)
                    applicationStartsWithSenna: allow to know if the application must be started at the same time as senna, by the program which uses senna (bool)
                    applicationChecksum: fingerprint of the files of the application when the class was created or reloaded, "" if a file can not be read (str) (readonly)
                    applicationState: state of the application at the last refresh: stopped, running or crashed (str) (readonly)
                    applicationProcess: program which executes the application, never saved (ApplicationProcess) (readonly)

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
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: WebApplication)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: WebApplication)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: WebApplication)
                    launch_web: method used by webLauncher.py for show the applications in the browsers, until ctrl+c (return: int (exit code of the program))
                    launch_interface: method used by webInterfaceLauncher.py for show the graphic interface in the browsers, until the request of the system (return: int (exit code of the program))
                    get_user_path: method used for get the path of a folder of senna in the folder of the user (return: str)

                start methods:
                    read_interface_choices: method used for read the parameters written by the WebInterface of the system: a wrong value is ignored (return: None)
                    set_home_choices: method used for choose the graphic interface shown in the browsers: its folder, and the file which opens it (return: bool (False if the class is locked or if a value is not conform))
                    set_start_choices: method used for choose who can enter: only this computer, or all the computers and phones of the house (return: bool (False if the class is locked or if a value is not conform))
                    prepare_password: method used for create the password of the visitors, the first time or if the user asks a new one (return: str (new password, "" if the old one is kept or if the file can not be written))
                    prepare_certificate: method used for get the certificate of the https, created again if it ends soon or if the address of the computer changed (return: str (path of the file, "" if it can not be created))
                    create_user_identifier: method used for choose who checks the accounts: here, the accounts are kept on this computer, the same as on the home page (return: UserIdentifier (None: only one password for the house))
                    get_user_identifier: method used for get the object which checks the accounts, created the first time (return: UserIdentifier (None: no account exists, only one password for the house))
                    create_server: method used for create the server, a daughter can write it again (return: WebServer)
                    prepare_home: method used for get the folder of the home page shown to the visitors, the same as on the screen (return: str)
                    get_page_colors: method used for give to the login the colors of the theme of the user (return: dict ({name of the color: color}))
                    find_applications: method used for find the applications of the user, the same as on the home page (return: list of str (folders))

                application methods:
                    on_start: work of the application: it starts the server, then waits the request of senna (return: None (RuntimeError if the server can not be started: senna writes it in the log of the application))
                    on_stop: method called at the end of the application: the windows of the visitors are closed (return: None)
    """

    # server of the application, created by create_server, never saved
    _webServer = None

    # object which checks the accounts, see get_user_identifier, never saved
    _userIdentifier = None

    # choices of the start, see launch_web
    _accountsAreNeeded = False
    _homeDirectory = ""
    _homeLauncherPath = ""
    _homeIsSpared = True
    _isOpenToTheHouse = False
    _port = WEB_PORT

    def __init__(self, applicationDirectory: str = "", applicationName: str = "", applicationVersion: str = BASIC_APPLICATION_VERSION, applicationAuthor: str = "", applicationDescription: str = "", applicationStartFile: str = BASIC_APPLICATION_START_FILE, applicationStartsWithSenna: bool = False, id: int = 0, readOnly: bool = True, classType: str = "WebApplication", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "WebApplication", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Application.__init__(self,
                                 applicationDirectory=applicationDirectory,
                                 applicationName=applicationName,
                                 applicationVersion=applicationVersion,
                                 applicationAuthor=applicationAuthor,
                                 applicationDescription=applicationDescription,
                                 applicationStartFile=applicationStartFile,
                                 applicationStartsWithSenna=applicationStartsWithSenna,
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
    @staticmethod
    def launch_web(webDirectory: str = "", isOpenToTheHouse: bool = False, port: int = WEB_PORT, newPasswordIsAsked: bool = False):
        """
            method used by webLauncher.py for show the applications in the browsers, until ctrl+c
            (webDirectory: "" for the folder .senna/web of the user)

                return:
                    int (exit code of the program)
        """
        exitCode = APPLICATION_REFUSED_CODE

        if webDirectory == "":
            webDirectory = WebApplication.get_user_path(WEB_FOLDER_NAME)

        record = ApplicationTool.read_process_record(webDirectory, APPLICATION_RUNNING_FILE_NAME)

        # two servers would use the same port and the same files
        if record != {} and ProcessTool.process_exists(record["pid"], record["identity"]):
            print("Le serveur web de senna est déjà lancé.")
        else:
            FolderTool.create_folder(ApplicationTool.join_path(webDirectory, APPLICATION_DATA_FOLDER_NAME), createParents=True)
            application = WebApplication(applicationDirectory=webDirectory, applicationName="senna web", readOnly=False)
            application.set_start_choices(isOpenToTheHouse, port)
            password = ""

            if application.get_user_identifier() is None:
                print("Aucun compte : un seul mot de passe pour la maison. Pour créer des comptes : python userLauncher.py")
                password = application.prepare_password(newPasswordIsAsked)
            else:
                print("Connexion avec les comptes de senna (nom et mot de passe).")

            # shown one time: only its fingerprint is kept
            if password != "":
                print(f"Mot de passe : {password}")
                print("Note-le : senna ne pourra pas te le redonner.")

            exitCode = application.run()

            if exitCode != APPLICATION_SUCCESS_CODE:
                print("Le serveur web n'a pas démarré, la raison est dans", application.get_data_path(APPLICATION_LOG_FILE_NAME))

        return exitCode

    @staticmethod
    def get_user_path(name: str):
        """
            method used for get the path of a folder of senna in the folder of the user

                return:
                    str
        """
        return os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, name)

    @classmethod
    def launch_interface(cls, webDirectory: str = ""):
        """
            method used by webInterfaceLauncher.py for show the graphic interface in the browsers, until the request of the system
            (the parameters are written in the data folder by the WebInterface. Here the accounts are always needed: nobody would read a password in a terminal)

                return:
                    int (exit code of the program)
        """
        exitCode = APPLICATION_REFUSED_CODE

        if webDirectory == "":
            webDirectory = cls.get_user_path(WEB_FOLDER_NAME)

        record = ApplicationTool.read_process_record(webDirectory, APPLICATION_RUNNING_FILE_NAME)

        # two servers would use the same port and the same files
        if record == {} or ProcessTool.process_exists(record["pid"], record["identity"]) == False:
            FolderTool.create_folder(ApplicationTool.join_path(webDirectory, APPLICATION_DATA_FOLDER_NAME), createParents=True)
            application = cls(applicationDirectory=webDirectory, applicationName="senna web", readOnly=False)
            application._accountsAreNeeded = True
            application.read_interface_choices()
            exitCode = application.run()

        return exitCode

    ###methods###
    """start methods"""
    def read_interface_choices(self):
        """
            method used for read the parameters written by the WebInterface of the system: a wrong value is ignored

                return:
                    None
        """
        choices = JsonFileTool.read_json_file(self.get_data_path(INTERFACE_CHOICES_FILE_NAME), defaultValue={})

        if self.check_attribute_type_conformity(choices, dict):
            self.set_start_choices(choices.get("isOpenToTheHouse", False), choices.get("port", WEB_PORT))
            self.set_home_choices(choices.get("homeDirectory", ""), choices.get("launcherPath", ""), choices.get("isSpared", True))

    def set_home_choices(self, homeDirectory: str = "", launcherPath: str = "", isSpared: bool = True):
        """
            method used for choose the graphic interface shown in the browsers: its folder, and the file which opens it ("": the ones of senna)
            (isSpared: if it can not be opened in a browser, the one of senna takes its place)

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(homeDirectory, str) and self.check_attribute_type_conformity(launcherPath, str) and self.check_attribute_type_conformity(isSpared, bool):
            self._homeDirectory = homeDirectory
            self._homeLauncherPath = launcherPath
            self._homeIsSpared = isSpared
            success = True

        return success

    def set_start_choices(self, isOpenToTheHouse: bool = False, port: int = WEB_PORT):
        """
            method used for choose who can enter: only this computer, or all the computers and phones of the house

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(isOpenToTheHouse, bool) and NetworkTool.check_port_conformity(port):
            self._isOpenToTheHouse = isOpenToTheHouse
            self._port = port
            success = True

        return success

    def prepare_password(self, newPasswordIsAsked: bool = False):
        """
            method used for create the password of the visitors, the first time or if the user asks a new one

                return:
                    str (new password, "" if the old one is kept or if the file can not be written)
        """
        password = ""
        path = self.get_data_path(WEB_PASSWORD_FILE_NAME)

        if newPasswordIsAsked or FileTool.file_exists(path) == False:
            newPassword = WebTool.create_password()

            if WebTool.write_private_file(path, json.dumps(WebTool.create_password_record(newPassword)).encode(BYTES_ENCODING)):
                password = newPassword

        return password

    def prepare_certificate(self):
        """
            method used for get the certificate of the https, created again if it ends soon or if the address of the computer changed

                return:
                    str (path of the file, "" if it can not be created)
        """
        path = self.get_data_path(WEB_CERTIFICATE_FILE_NAME)
        address = WebTool.get_house_address()

        if WebTool.is_certificate_usable(path, address) == False and WebTool.create_certificate(path, address) == False:
            path = ""

        return path

    def create_user_identifier(self):
        """
            method used for choose who checks the accounts: here, the accounts are kept on this computer, the same as on the home page
            (another computer writes it again and returns a UserClient: homeAutomationSystem checks the accounts)

                return:
                    UserIdentifier (None: only one password for the house)
        """
        return UserManager.create_computer_manager(self.get_user_path(USERS_FOLDER_NAME))

    def get_user_identifier(self):
        """
            method used for get the object which checks the accounts, created the first time

                return:
                    UserIdentifier (None: no account exists, only one password for the house)
        """
        if self._userIdentifier is None:
            identifier = self.create_user_identifier()

            # accounts which can not be read are never replaced by the password of the house, see has_users
            if self._accountsAreNeeded or self.check_attribute_type_conformity(identifier, UserManager) == False or identifier.has_users():
                self._userIdentifier = identifier

        return self._userIdentifier

    def create_server(self):
        """
            method used for create the server, a daughter can write it again

                return:
                    WebServer
        """
        return WebServer(serverPort=self._port, serverIsOpen=self._isOpenToTheHouse, readOnly=False)

    def prepare_home(self):
        """
            method used for get the folder of the home page shown to the visitors, the same as on the screen
            (a daughter which returns "" only shows the list of the applications)

                return:
                    str
        """
        homeDirectory = self._homeDirectory or self.get_user_path(HOME_FOLDER_NAME)
        FolderTool.create_folder(ApplicationTool.join_path(homeDirectory, APPLICATION_DATA_FOLDER_NAME), createParents=True)

        return homeDirectory

    def get_page_colors(self):
        """
            method used for give to the login the colors of the theme of the user

                return:
                    dict ({name of the color: color})
        """
        theme = GraphicTheme(readOnly=False)
        path = self.get_user_path(GRAPHIC_THEME_FILE_NAME)

        if FileTool.file_exists(path):
            theme.load_theme(path)

        return theme.themeColors

    def find_applications(self):
        """
            method used for find the applications of the user, the same as on the home page

                return:
                    list of str (folders)
        """
        return ApplicationTool.find_applications(self.get_user_path(HOME_APPLICATIONS_FOLDER_NAME))

    """application methods"""
    def on_start(self):
        """
            work of the application: it starts the server, then waits the request of senna

                return:
                    None (RuntimeError if the server can not be started: senna writes it in the log of the application)
        """
        if WebTool.is_web_installed() == False:
            raise RuntimeError("websockets is not installed: python -m pip install websockets")

        self._webServer = self.create_server()
        self._webServer.set_password_record(JsonFileTool.read_json_file(self.get_data_path(WEB_PASSWORD_FILE_NAME), defaultValue={}))
        self._webServer.set_applications_method(self.find_applications)
        self._webServer.set_home_directory(self.prepare_home())
        self._webServer.set_home_launcher(self._homeLauncherPath, self._homeIsSpared)
        self._webServer.set_colors_method(self.get_page_colors)

        if self.get_user_identifier() is not None:
            self._webServer.set_user_identifier(self.get_user_identifier())

        # on the computer itself, nobody can listen: the browser must not warn for nothing
        if self._webServer.serverIsOpen:
            self._webServer.set_certificate_path(self.prepare_certificate())

        if self._webServer.start() == False:
            raise RuntimeError("the server can not be started: the port is already used, or the certificate can not be created")

        print(f"Adresse : {self._webServer.get_url()}", flush=True)
        print("Ctrl+C pour arrêter", flush=True)
        self.wait_stop()

    def on_stop(self):
        """
            method called at the end of the application: the windows of the visitors are closed

                return:
                    None
        """
        if self._webServer is not None:
            self._webServer.stop()
