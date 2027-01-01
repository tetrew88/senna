"""extra import"""
import os

"""core imports"""
from globalValues import APPLICATION_FAILURE_CODE
from globalValues import APPLICATION_STOP_CHECK_INTERVAL
from globalValues import APPLICATION_SUCCESS_CODE
from globalValues import BASIC_APPLICATION_START_FILE
from globalValues import BASIC_APPLICATION_VERSION
from globalValues import GRAPHIC_MODS_FOLDER_NAME
from globalValues import GRAPHIC_THEME_FILE_NAME
from globalValues import SENNA_USER_FOLDER_NAME
from globalValues import USER_CATEGORY_BASIC
from globalValues import USER_CATEGORY_SUPER_USER
from classes.applications.application import *
from classes.graphics.elements.containers.graphicWindow import GraphicWindow
from classes.graphics.elements.graphicElement import GraphicElement
from classes.mods.modManager import ModManager
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.qtTools.qtTool import QtTool
from classes.tools.userTools.userTool import UserTool
from classes.users.userRightManager import UserRightManager
from classes.users.userSession import UserSession

"""basic values"""
BASIC_DESCRIPTION = "instance of graphic application"
BASIC_CLASS_DESCRIPTION = "application with a window"

class GraphicApplication(Application):
    """
        application with a window, class mother of the graphic applications created by the users:

            example of application (file application.py, next to application.json):
                from classes.applications.graphicApplication import GraphicApplication

                class LightApplication(GraphicApplication):
                    def create_content(self, window):
                        button = self.get_element_class("Button")(elementName="light", inputText="Light", readOnly=False)
                        button.set_change_method(self.change_light)
                        window.add_element(button)

                    def change_light(self, name):
                        self.write_log("the button is touched")

            the user starts it as any other application, see Application
            closing the window stops the application, and senna closes the window when it stops the application

            the user can personalise it without changing its files:
                ~/.senna/graphicTheme.json: colors, fonts and sizes of all the applications, see GraphicTheme
                data/mods: mods of the application, enabled only if the user authorized them, see ModManager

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

                graphic application informations (values of the sheet, see ApplicationTool):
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
                __init__: init of the class, raise an error if a value is not conform (written in Application)
                    create_content: method written again by the user in its daughter: it adds the elements in the window, before its opening (return: None)
                    create_window: method used for create the window, the user can write it again for choose the size, the columns or the full screen (return: GraphicWindow)
                    create_theme: method used for create the theme: the one of senna or of a mod, then the changes chosen by the user in ~/.senna/graphicTheme.json (return: GraphicTheme)
                    get_window: method used for get the window of the application (return: GraphicWindow (None before the start of the application))
                    get_element: method used for get an element of the window from its name (return: GraphicElement (None if the name is unknown))
                    get_element_class: method used for get the class of an element, replaced or not by a mod (return: class (KeyError if the name is unknown))
                    repeat: method used for call a method again and again during the life of the window (example: read a temperature) (return: bool (False if the method can not be called))

                mods methods:
                    get_mod_manager: method used for get the manager of the mods of the application, installed in data/mods (return: ModManager)
                    get_class_registry: method used for get the registry of the application, which contains the classes of its mods (return: ClassRegistry)
                    enable_mods: method used for enable the mods authorized by the user, before the creation of the window (return: None)

                widget methods:
                    prepare_start: method used by run before on_start: the widget is created later by on_start, it can need the mods (return: None)
                    start_widget: method used for give the widget to the home page; in the browser of a visitor, it is created but not given (return: bool (False if the application has no widget))
                    receive_widget_change: method called when the user touches the widget on the home page: the main thread does the work, as for a touch on the window (return: None)

                web methods:
                    run_for_visitor: method used by WebWindow for execute the application in a second program, for only one visitor: the window is shown in its browser (return: int (exit code of the program))
                    on_visitor_return: method called when a visitor comes back from an application opened over this one, in the same browser: only the home page uses it (return: None)

                window methods:
                    on_start: work of the application: it enables the mods, creates the window, and shows it until its closing or the request of senna (return: None (RuntimeError if there is no screen, or if Qt is not installed: senna writes it in the log of the application))
                    check_stop: method called regularly during the life of the window: it closes it if senna asks to the application to stop (return: None)
                    close_window: method called when the user closes the window: the application stops (return: None)
                    end_window: method used for stop the timers, remove the window and disable the mods, at the end of the application (return: None)

                user methods:
                    create_user_identifier: method written again by an application which asks a login: the object which checks the accounts (return: UserIdentifier (None: the application does not ask a login))
                    get_user_identifier: method used for get the object which checks the accounts, created the first time (return: UserIdentifier (None: the application does not ask a login))
                    set_user_session_token: method used before run by the program which shows the application to a visitor of the network: the visitor is already connected (return: bool)
                    get_user_session: method used for get the session of the connected user, with its current category and rights (return: UserSession (False if nobody is connected))

                rights methods:
                    get_right_manager: method used for get the class which knows the rights and checks them, with the ones of the mods (return: UserRightManager)
                    get_right_user: method used for get the person whose rights are checked (return: UserSession (None: nobody has to login here, everything is allowed. False: nobody is connected))
                    is_allowed: method used for know if the connected user has a right, without event: for choose what is shown (return: bool)
                    check_right: method used when the connected user does something which needs a right: a refusal gives an event (return: bool)

                tools methods:
                    get_user_theme_path: method used for get the path of the theme chosen by the user for all the applications (return: str)
    """

    # values which only exist in the current program, never saved
    _window = None
    _userIdentifier = None
    _userSessionToken = ""
    _userIsVisitor = False
    _rightManager = None
    _modManager = None
    _webWindow = None

    def __init__(self, applicationDirectory: str = "", applicationName: str = "", applicationVersion: str = BASIC_APPLICATION_VERSION, applicationAuthor: str = "", applicationDescription: str = "", applicationStartFile: str = BASIC_APPLICATION_START_FILE, applicationStartsWithSenna: bool = False, id: int = 0, readOnly: bool = True, classType: str = "GraphicApplication", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "GraphicApplication", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # timers of the window, see repeat
            self._timers = []

        except Exception as error:
            raise error

    ###methods###
    """methods written by the user in its daughter"""
    def create_content(self, window: GraphicWindow):
        """
            method written again by the user in its daughter: it adds the elements in the window, before its opening

                return:
                    None
        """
        pass

    def create_window(self):
        """
            method used for create the window, the user can write it again for choose the size, the columns or the full screen
            (use get_element_class: a mod can then replace the class of the window)

                return:
                    GraphicWindow
        """
        return self.get_element_class("GraphicWindow")(elementName="window", windowTitle=self.applicationName, readOnly=False)

    def create_theme(self):
        """
            method used for create the theme: the one of senna or of a mod, then the changes chosen by the user in ~/.senna/graphicTheme.json

                return:
                    GraphicTheme
        """
        theme = self.get_class_registry().get_class("GraphicTheme")(readOnly=False)
        themePath = self.get_user_theme_path()

        if FileTool.file_exists(themePath) and theme.load_theme(themePath) == False:
            self.write_log("the theme of the user is not conform, the basic one is used", "WARNING")

        return theme

    """methods used in the code of the application"""
    def get_window(self):
        """
            method used for get the window of the application

                return:
                    GraphicWindow (None before the start of the application)
        """
        return self._window

    def get_element(self, name: str):
        """
            method used for get an element of the window from its name

                return:
                    GraphicElement (None if the name is unknown)
        """
        element = None

        if self._window is not None:
            element = self._window.get_element(name)

        return element

    def get_element_class(self, className: str):
        """
            method used for get the class of an element, replaced or not by a mod

                example:
                    button = self.get_element_class("Button")(elementName="open", inputText="Open", readOnly=False)

                return:
                    class (KeyError if the name is unknown)
        """
        return GraphicElement.get_element_class(className)

    def repeat(self, method, interval):
        """
            method used for call a method again and again during the life of the window (example: read a temperature)
            (interval: in seconds; the method must be short: the window waits its end, use a thread for a long work)

                return:
                    bool (False if the method can not be called)
        """
        success = False
        timer = QtTool.start_timer(method, interval)

        if timer is not None:
            # kept: Qt stops a timer that nobody uses
            self._timers.append(timer)
            success = True

        return success

    """mods methods"""
    def get_mod_manager(self):
        """
            method used for get the manager of the mods of the application, installed in data/mods

                return:
                    ModManager
        """
        if self._modManager is None:
            self._modManager = ModManager(modsDirectory=self.get_data_path(GRAPHIC_MODS_FOLDER_NAME), readOnly=False)

        return self._modManager

    def get_class_registry(self):
        """
            method used for get the registry of the application, which contains the classes of its mods

                return:
                    ClassRegistry
        """
        return self.get_mod_manager().classRegistry

    def enable_mods(self):
        """
            method used for enable the mods authorized by the user, before the creation of the window

                return:
                    None
        """
        modManager = self.get_mod_manager()
        modManager.find_mods()
        modManager.enable_mods()

        for name in modManager.enabledModsNames:
            self.write_log(f"mod enabled: {name}")

        for name in modManager.get_unauthorized_mods():
            self.write_log(f"mod not authorized: {name}", "WARNING")

    """widget methods"""
    def prepare_start(self):
        """
            method used by run before on_start: the widget is created later by on_start, it can need the mods

                return:
                    None
        """
        pass

    def start_widget(self):
        """
            method used for give the widget to the home page
            (in the browser of a visitor, it is only created: the methods of the user can use its elements, but the home page already has the widget of the real application)

                return:
                    bool (False if the application has no widget)
        """
        if self._webWindow is None:
            success = Application.start_widget(self)
        else:
            success = self.create_widget() is not None

        return success

    def receive_widget_change(self, element, value):
        """
            method called when the user touches the widget on the home page: the main thread does the work, as for a touch on the window

                return:
                    None
        """
        QtTool.call_in_window(element.receive_change, value)

    """web methods"""
    def run_for_visitor(self, webWindow):
        """
            method used by WebWindow for execute the application in a second program, for only one visitor: the window is shown in its browser
            (the application started by senna is not touched: this program does not write its running file, but the two share the data folder)

                return:
                    int (exit code of the program)
        """
        exitCode = APPLICATION_SUCCESS_CODE
        self._webWindow = webWindow

        try:
            self.on_start()
        except Exception as error:
            self.write_error(error)
            exitCode = APPLICATION_FAILURE_CODE

        try:
            self.on_stop()
        except Exception as error:
            self.write_error(error)

        return exitCode

    def on_visitor_return(self, applicationName: str, isFailed: bool):
        """
            method called when a visitor comes back from an application opened over this one, in the same browser: only the home page uses it
            (applicationName: name of the folder of the application, isFailed: its window could not be opened)

                return:
                    None
        """
        pass

    """window methods"""
    def on_start(self):
        """
            work of the application: it enables the mods, creates the window, and shows it until its closing or the request of senna
            (the user writes create_content, not this method)

                return:
                    None (RuntimeError if there is no screen, or if Qt is not installed: senna writes it in the log of the application)
        """
        if QtTool.create_application(self.applicationName) == False:
            raise RuntimeError("the window can not be opened: Qt (PySide6-Essentials) is not installed, or there is no screen")

        QtTool.set_error_method(self.write_error)

        try:
            self.enable_mods()
            GraphicElement.set_class_registry(self.get_class_registry())
            GraphicElement.set_graphic_theme(self.create_theme())

            # before the content: an element of the window can use those of the widget
            self.start_widget()
            self._window = self.create_window()
            self.create_content(self._window)
            self._window.set_close_method(self.close_window)
            self.repeat(self.check_stop, APPLICATION_STOP_CHECK_INTERVAL)

            if self.is_stop_asked() == False:
                if self._webWindow is None:
                    self._window.open()
                else:
                    self._webWindow.open(self._window)

                QtTool.run_application()
        finally:
            self.end_window()

    def check_stop(self):
        """
            method called regularly during the life of the window: it closes it if senna asks to the application to stop

                return:
                    None
        """
        if self.is_stop_asked():
            QtTool.stop_application()

    def close_window(self):
        """
            method called when the user closes the window: the application stops

                return:
                    None
        """
        self.ask_stop()
        QtTool.stop_application()

    def end_window(self):
        """
            method used for stop the timers, remove the window and disable the mods, at the end of the application

                return:
                    None
        """
        for timer in self._timers:
            QtTool.stop_timer(timer)

        self._timers.clear()

        if self._window is not None:
            self._window.set_close_method(None)
            self._window.remove_widget()

        self.get_mod_manager().disable_mods()
        QtTool.set_error_method(None)

    """user methods"""
    def create_user_identifier(self):
        """
            method written again by an application which asks a login: the object which checks the accounts
            (UserManager on the computer which keeps the accounts, UserClient on the others)

                return:
                    UserIdentifier (None: the application does not ask a login)
        """
        return None

    def get_user_identifier(self):
        """
            method used for get the object which checks the accounts, created the first time

                return:
                    UserIdentifier (None: the application does not ask a login)
        """
        if self._userIdentifier is None:
            self._userIdentifier = self.create_user_identifier()

        return self._userIdentifier

    def set_user_session_token(self, sessionToken: str):
        """
            method used before run by the program which shows the application to a visitor of the network: the visitor is already connected
            (then the application never asks a password itself, and it never keeps the token)

                return:
                    bool
        """
        success = False

        if self.readOnly == False and UserTool.check_token_conformity(sessionToken):
            self._userSessionToken = sessionToken
            self._userIsVisitor = True
            success = True

        return success

    def get_user_session(self):
        """
            method used for get the session of the connected user, with its current category and rights

                example:
                    session = self.get_user_session()

                    if session is not False:
                        session.userName

                for know what this user can do, see is_allowed and check_right

                return:
                    UserSession (False if nobody is connected)
        """
        session = False

        if self._userSessionToken != "" and self.get_user_identifier() is not None:
            session = self.get_user_identifier().check_session(self._userSessionToken)

        return session

    """rights methods"""
    def get_right_manager(self):
        """
            method used for get the class which knows the rights and checks them, with the ones of the mods

                return:
                    UserRightManager
        """
        if self._rightManager is None:
            identifier = self.get_user_identifier()

            if identifier is None:
                self._rightManager = UserRightManager(managerName="rights", readOnly=False)
            else:
                self._rightManager = identifier.get_right_manager()

            self._rightManager.set_class_registry(self.get_class_registry())

        return self._rightManager

    def get_right_user(self):
        """
            method used for get the person whose rights are checked
            (without login, everything is allowed on the screen. A visitor who entered with the password of the house has the rights of an inhabitant, never the ones of an administrator)

                return:
                    UserSession (None: nobody has to login here, everything is allowed. False: nobody is connected)
        """
        if self.get_user_identifier() is not None:
            rightUser = self.get_user_session()
        elif self._userIsVisitor:
            # the visitor has an account but the application can not read it, see create_user_identifier: nothing is allowed
            rightUser = False
        elif self._webWindow is not None:
            rightUser = UserSession(userCategories=[USER_CATEGORY_SUPER_USER, USER_CATEGORY_BASIC])
        else:
            rightUser = None

        return rightUser

    def is_allowed(self, rightName: str):
        """
            method used for know if the connected user has a right, without event: for choose what is shown

                example:
                    if self.is_allowed(USER_RIGHT_CONTROL_LIGHTS):
                        window.add_element(button)

                return:
                    bool
        """
        rightUser = self.get_right_user()

        return rightUser is None or self.get_right_manager().is_allowed(rightUser, rightName)

    def check_right(self, rightName: str):
        """
            method used when the connected user does something which needs a right: a refusal gives an event, see on_event of the UserRightManager

                example:
                    if self.check_right(USER_RIGHT_OPEN_DOORS):
                        deviceManager.request_value(garage.uuid, "movement", "opening")

                return:
                    bool
        """
        rightUser = self.get_right_user()

        return rightUser is None or self.get_right_manager().check_right(rightUser, rightName)

    """tools methods"""
    def get_user_theme_path(self):
        """
            method used for get the path of the theme chosen by the user for all the applications

                return:
                    str
        """
        return os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, GRAPHIC_THEME_FILE_NAME)
