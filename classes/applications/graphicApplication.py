"""extra import"""
import base64
import os
import threading
import time

"""core imports"""
from globalValues import APPLICATION_FAILURE_CODE
from globalValues import APPLICATION_STOP_CHECK_INTERVAL
from globalValues import APPLICATION_SUCCESS_CODE
from globalValues import BASIC_APPLICATION_START_FILE
from globalValues import BASIC_APPLICATION_VERSION
from globalValues import GRAPHIC_LOCK_CHECK_INTERVAL
from globalValues import GRAPHIC_LOCK_TEXTS
from globalValues import GRAPHIC_MODS_FOLDER_NAME
from globalValues import GRAPHIC_THEME_FILE_NAME
from globalValues import KEYBOARD_BASIC_LAYOUT
from globalValues import KEYBOARD_MODE_AUTO
from globalValues import KEYBOARD_MODE_NEVER
from globalValues import KEYBOARD_MODES
from globalValues import SENNA_USER_FOLDER_NAME
from globalValues import USER_CATEGORY_BASIC
from globalValues import USER_CATEGORY_SUPER_USER
from globalValues import WINDOW_ACTION_CLOSE
from globalValues import WINDOW_ACTION_PICTURE
from globalValues import WINDOW_ACTION_SHOW
from globalValues import WINDOW_PICTURE_HEIGHT
from globalValues import WINDOW_PICTURE_QUALITY
from globalValues import WINDOW_PICTURE_WIDTH
from globalValues import WINDOW_STATE_INTERVAL
from classes.applications.application import *
from classes.graphics.elements.containers.graphicWindow import GraphicWindow
from classes.graphics.elements.graphicElement import GraphicElement
from classes.mods.modManager import ModManager
from classes.persons.personPreference import PersonPreference
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.keyboardTools.keyboardTool import KeyboardTool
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
                    run: method used for execute the application until its end, in its own program, or in the browser of a visitor (return: int (exit code of the program))
                    run_for_visitor: method used by WebWindow for execute the application in a second program, for only one visitor: the window is shown in its browser (return: int (exit code of the program))
                    on_visitor_return: method called when a visitor comes back from an application opened over this one, in the same browser: only the home page uses it (return: None)

                window methods:
                    on_start: work of the application: it enables the mods, creates the window, and shows it until its closing or the request of senna (return: None (RuntimeError if there is no screen, or if Qt is not installed: senna writes it in the log of the application))
                    share_window: method used for let the home page show this window with the other opened ones: see its picture, come back to it, close it (return: bool (False if the window is not shared))
                    update_window_state: method called regularly: the home page knows the title of the window, and if it is opened (return: None)
                    execute_window_action: method called when the user touches this window in the list of the home page (return: None)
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

                persons methods:
                    is_old_enough: method used for know if the connected user has at least an age (return: bool (False if its age is not known. True if nobody has to login here, as for the rights))
                    get_person_information: method used for read an information or a preference of the connected person (return: value (None if it is not known, or if the administrator has not allowed it))
                    set_person_preference: method used for write a preference of the connected person, only one added with add_person_preference (return: bool)
                    ask_person_access: method used at the start for ask all the informations useful for the application: the administrator chooses (return: bool)
                    add_person_preference: method used at the start for add a preference: each person fills it with the others, the application can always read it (return: bool)

                keyboard methods:
                    set_keyboard_mode: method used for show a keyboard at the bottom of the window when the user writes in a field (return: bool (False if a value is not conform))
                    get_keyboard_mode: method used for get the mode chosen with set_keyboard_mode (return: str)
                    receive_text_field: method called when the user comes in a field, touches it again, or leaves it (None) (return: None)
                    receive_real_key: method called when the user writes with a real keyboard: the one of the screen leaves, except if the user always wants it (return: None)
                    show_keyboard: method used for show the keyboard of the screen now, written again by an application which has its own one (return: bool (False if the window is not created, or if the field is not in it))
                    hide_keyboard: method used for hide the keyboard of the screen: a touch on the field shows it again (return: bool (False if there is no keyboard))

                lock methods:
                    set_lock_delay: method used for lock the screen when nobody touches the window: it is blurred, and the user writes its password again (return: bool (False if the value is not conform))
                    on_activity: method called at each touch, movement of the mouse or key: the wait starts again (return: None)
                    check_lock: method called regularly: it locks the screen after the delay (return: None)
                    get_lock_user_name: method used for get the name of the connected user, shown on the locked screen (return: str ("" if nobody is connected: there is no password to ask, the screen is never locked))
                    is_screen_locked: method used for know if the password must be written again: nothing is allowed before, see get_right_user (return: bool)
                    lock_screen: method used for lock the screen now, for example with a button: the session is locked too, its token has no right anymore (return: bool (False if nobody is connected, or if the screen is already locked))
                    mark_locked: method used for refuse everything immediately, any thread can use it: the blurred screen comes just after (return: bool (False if nobody is connected, or if the screen is already locked))
                    show_lock_screen: method used for show the blurred screen with the field of the password, above the window (return: bool (False if the window is not opened yet: check_lock tries again))
                    hide_lock_screen: method used for give back the window to the user (return: None)
                    on_unlock: method called after the return of a user, written again by an application which must show something again (return: None)
                    ask_unlock: method called by the locked screen when the user has written its password: the check is slow, a thread does it (return: None)
                    unlock_screen: method executed by the thread of ask_unlock: the session is unlocked, or a new one is opened if it is expired (return: bool (False if the password is refused: the reason is shown))
                    open_new_session: method used when the old session is expired: same user, new session (return: UserSession (False if the password is refused))
                    receive_unlocked_session: method called by the thread of ask_unlock when the password is right, before the return of the window (return: None)
                    show_lock_message: method used for change the text of the locked screen, any thread can use it (return: None)
                    leave_lock_screen: method called by the button which connects another user: the session is closed (return: None)
                    forget_locked_user: method called when the user leaves the locked screen: nobody is connected anymore (return: None)
                    get_lock_text: method used for get a text of the locked screen, written again for another language (see GRAPHIC_LOCK_TEXTS) (return: str)
                    start_lock_thread: method used for execute a work on the session without blocking the window (return: None)
                    show_lock_pin: method executed by a thread after show_lock_screen: the digits of the PIN code take the place of the password if the user has one (return: bool (False if the PIN code can not be used))
                    ask_pin_unlock: method called by the locked screen when the user has written its PIN code: the check is slow, a thread does it (return: None)
                    unlock_screen_with_pin: method executed by the thread of ask_pin_unlock: the session is unlocked, a new one is never opened with a PIN code (return: bool (False if the PIN code is refused: the reason is shown))

                tools methods:
                    get_user_theme_path: method used for get the path of the theme chosen by the user for all the applications (return: str)
    """

    # False: the home page does not show the window of this application with the other opened ones
    windowIsShared = True

    # link with the browser of the visitor who waits the next application of this program, see run (None: the window is shown on the screen)
    visitorWindow = None

    # values which only exist in the current program, never saved
    _window = None
    _userIdentifier = None
    _userSessionToken = ""
    _userIsVisitor = False
    _rightManager = None
    _modManager = None
    _webWindow = None
    # last picture asked by the home page, never saved
    _windowPicture = ""

    # keyboard of the screen, see set_keyboard_mode, never saved
    _keyboardMode = KEYBOARD_MODE_NEVER
    _keyboardLayout = KEYBOARD_BASIC_LAYOUT
    _fieldListener = None
    # True after a key of a real keyboard: it can be on another computer (example: VNC), this one does not see it plugged
    _realKeyboardIsUsed = False

    # locked screen, see set_lock_delay, never saved: the reason is "" if the screen is not locked
    _lockDelay = 0
    _lockReason = ""
    _lockUserName = ""
    _lockScreen = None
    _lastActivity = 0
    _activityListener = None
    _unlockInProgress = False
    _unlockCount = 0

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
    def run(self):
        """
            method used for execute the application until its end, in its own program
            (the launcher of an interface can be executed for a visitor, see launch_interface of the WebWindow: its window is then shown in the browser, the launcher has nothing to change)

                return:
                    int (exit code of the program)
        """
        webWindow = GraphicApplication.visitorWindow

        if webWindow is None:
            exitCode = Application.run(self)
        else:
            # only one application by visitor
            GraphicApplication.visitorWindow = None
            exitCode = webWindow.show_application(self)

        return exitCode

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
            self.share_window()

            if self.is_stop_asked() == False:
                if self._webWindow is None:
                    self._window.open()
                else:
                    self._webWindow.open(self._window)

                QtTool.run_application()
        finally:
            self.end_window()

    def share_window(self):
        """
            method used for let the home page show this window with the other opened ones: see its picture, come back to it, close it
            (the link of the widget is used, it never leaves the computer. In the browser of a visitor, nothing is shared)

                return:
                    bool (False if the window is not shared)
        """
        success = False

        if self.windowIsShared and self._webWindow is None:
            if self._widgetServer is None:
                # imported here, as for a widget: an application which shares nothing does not need it
                from classes.applications.widgets.widgetServer import WidgetServer

                self._widgetServer = WidgetServer(applicationDirectory=self.applicationDirectory, readOnly=False)
                self._widgetServer.start()

            # the thread of the link receives the action, the main thread does the work
            self._widgetServer.set_window_method(lambda action: QtTool.call_in_window(self.execute_window_action, action))
            self.update_window_state()
            self.repeat(self.update_window_state, WINDOW_STATE_INTERVAL)
            success = True

        return success

    def update_window_state(self):
        """
            method called regularly: the home page knows the title of the window, and if it is opened

                return:
                    None
        """
        if self._widgetServer is not None and self._window is not None:
            isVisible = QtTool.is_widget_visible(self._window.get_widget())
            # a hidden window does not keep its picture
            picture = self._windowPicture if isVisible else ""
            self._widgetServer.set_window_state({"title": self._window.windowTitle or self.applicationName, "isVisible": isVisible, "picture": picture})

    def execute_window_action(self, action: str):
        """
            method called when the user touches this window in the list of the home page (action: see WINDOW_ACTIONS)

                return:
                    None
        """
        if self._window is not None:
            if action == WINDOW_ACTION_SHOW:
                QtTool.show_window_in_front(self._window.get_widget())
            elif action == WINDOW_ACTION_CLOSE:
                # as the button of the window: close_window is called
                self._window.close()
            elif action == WINDOW_ACTION_PICTURE:
                picture = QtTool.create_window_picture(self._window.get_widget(), WINDOW_PICTURE_WIDTH, WINDOW_PICTURE_HEIGHT, WINDOW_PICTURE_QUALITY)
                self._windowPicture = base64.b64encode(picture).decode(BYTES_ENCODING)

            self.update_window_state()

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
        QtTool.stop_listen_activity(self._activityListener)
        self._activityListener = None
        QtTool.stop_listen_text_fields(self._fieldListener)
        self._fieldListener = None
        self._lockScreen = None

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
        if self.is_screen_locked():
            rightUser = False
        elif self.get_user_identifier() is not None:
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

    """persons methods"""
    def is_old_enough(self, minimumAge: int):
        """
            method used for know if the connected user has at least an age

                example:
                    if self.is_old_enough(12):
                        self.play(film)

                return:
                    bool (False if its age is not known. True if nobody has to login here, as for the rights)
        """
        rightUser = self.get_right_user()

        return rightUser is None or (rightUser is not False and rightUser.is_old_enough(minimumAge))

    def get_person_information(self, informationName: str):
        """
            method used for read an information or a preference of the connected person
            (the first time, it is asked to the administrator: see the page "Accès des applis" of the interface)

                example:
                    self.get_person_information("filmLanguage")

                return:
                    value (None if it is not known, or if the administrator has not allowed it)
        """
        value = None

        if self.get_user_identifier() is not None and self.is_screen_locked() == False:
            value = self.get_user_identifier().get_person_information(self._userSessionToken, informationName, self.applicationName)

        return value

    def set_person_preference(self, preferenceName: str, value):
        """
            method used for write a preference of the connected person, only one added with add_person_preference

                return:
                    bool
        """
        return self.get_user_identifier() is not None and self.is_screen_locked() == False and self.get_user_identifier().set_person_preference(self._userSessionToken, preferenceName, value, self.applicationName)

    def ask_person_access(self, informationsNames: list):
        """
            method used at the start for ask all the informations useful for the application: the administrator chooses

                return:
                    bool
        """
        return self.get_user_identifier() is not None and self.get_user_identifier().ask_person_access(informationsNames, self.applicationName)

    def add_person_preference(self, preference: PersonPreference):
        """
            method used at the start for add a preference: each person fills it with the others, the application can always read it

                example:
                    self.add_person_preference(PersonPreference(personPreferenceName="meteo.city", personPreferenceText="Ville", personPreferenceGroup="Météo"))

                return:
                    bool
        """
        return self.get_user_identifier() is not None and self.get_user_identifier().add_person_preference(preference, self.applicationName)

    """keyboard methods"""
    def set_keyboard_mode(self, mode: str = KEYBOARD_MODE_AUTO, layout: str = ""):
        """
            method used for show a keyboard at the bottom of the window when the user writes in a field
                - mode: "auto" (only if the user touches the field with the finger, or if the computer has no real keyboard), "always" or "never"
                - layout: name of the keyboard ("": the one of the language, see KeyboardTool)
            (used for the first time in create_content or later, in the thread of the window. In a browser, the phone shows its own keyboard: nothing is done)

                return:
                    bool (False if a value is not conform)
        """
        success = False

        if layout == "":
            layout = KeyboardTool.get_language_layout()

        if mode in KEYBOARD_MODES and layout in KeyboardTool.get_layouts_names():
            self._keyboardMode = mode
            self._keyboardLayout = layout
            self.hide_keyboard()

            if self._fieldListener is None and self._webWindow is None and mode != KEYBOARD_MODE_NEVER:
                self._fieldListener = QtTool.listen_text_fields(self.receive_text_field, self.receive_real_key)

            success = True

        return success

    def get_keyboard_mode(self):
        """
            method used for get the mode chosen with set_keyboard_mode

                return:
                    str
        """
        return self._keyboardMode

    def receive_text_field(self, field, isFinger: bool):
        """
            method called when the user comes in a field, touches it again, or leaves it (None)

                return:
                    None
        """
        if field is None or QtTool.has_text_field_own_keys(field):
            self.hide_keyboard()
        elif KeyboardTool.is_keyboard_needed(self._keyboardMode, isFinger) and (self._realKeyboardIsUsed == False or isFinger or self._keyboardMode != KEYBOARD_MODE_AUTO):
            self._realKeyboardIsUsed = False
            self.show_keyboard(field)

    def receive_real_key(self):
        """
            method called when the user writes with a real keyboard: the one of the screen leaves, except if the user always wants it

                return:
                    None
        """
        self._realKeyboardIsUsed = True

        if self._keyboardMode == KEYBOARD_MODE_AUTO:
            self.hide_keyboard()

    def show_keyboard(self, field):
        """
            method used for show the keyboard of the screen now, written again by an application which has its own one

                return:
                    bool (False if the window is not created, or if the field is not in it)
        """
        success = False

        if self._window is not None and self._window.get_widget() is not None:
            keyboard = self._window.get_keyboard()

            if keyboard is None or keyboard.keyboardLayout != self._keyboardLayout:
                keyboard = self.get_element_class("VirtualKeyboard")(elementName="virtualKeyboard", keyboardLayout=self._keyboardLayout, readOnly=False)
                # later: the key is released before the end of the keyboard
                keyboard.set_hide_method(lambda: QtTool.call_in_window(self.hide_keyboard))

            if keyboard.get_field() is not field or keyboard.get_widget() is None:
                success = self._window.show_keyboard(keyboard, field)
            else:
                success = True

        return success

    def hide_keyboard(self):
        """
            method used for hide the keyboard of the screen: a touch on the field shows it again

                return:
                    bool (False if there is no keyboard)
        """
        return self._window is not None and self._window.hide_keyboard()

    """lock methods"""
    def set_lock_delay(self, delay):
        """
            method used for lock the screen when nobody touches the window: it is blurred, and the user writes its password again
            (delay: in seconds, 0: never. Used for the first time in create_content or later, in the thread of the window)

                return:
                    bool (False if the value is not conform)
        """
        success = False

        if self.check_attribute_type_conformity(delay, (int, float)) and self.check_attribute_type_conformity(delay, bool) == False and delay >= 0:
            self._lockDelay = delay
            self.on_activity()

            if self._activityListener is None:
                self._activityListener = QtTool.listen_activity(self.on_activity)
                self.repeat(self.check_lock, GRAPHIC_LOCK_CHECK_INTERVAL)

            success = True

        return success

    def on_activity(self):
        """
            method called at each touch, movement of the mouse or key: the wait starts again

                return:
                    None
        """
        self._lastActivity = time.monotonic()

    def check_lock(self):
        """
            method called regularly: it locks the screen after the delay

                return:
                    None
        """
        if self._webWindow is not None and self._webWindow.is_hidden():
            # the visitor uses another application, opened over this one
            self.on_activity()

        if self.is_screen_locked():
            # locked before the opening of the window, or by a thread
            self.show_lock_screen()
        elif self._lockDelay > 0 and time.monotonic() - self._lastActivity >= self._lockDelay:
            self.lock_screen()

    def get_lock_user_name(self):
        """
            method used for get the name of the connected user, shown on the locked screen

                return:
                    str ("" if nobody is connected: there is no password to ask, the screen is never locked)
        """
        return getattr(self.get_user_session(), "userName", "")

    def is_screen_locked(self):
        """
            method used for know if the password must be written again: nothing is allowed before, see get_right_user

                return:
                    bool
        """
        return self._lockReason != ""

    def lock_screen(self, reason: str = "locked"):
        """
            method used for lock the screen now, for example with a button: the session is locked too, its token has no right anymore
            (reason: name of the text shown, one of GRAPHIC_LOCK_TEXTS)

                return:
                    bool (False if nobody is connected, or if the screen is already locked)
        """
        success = self.mark_locked(reason)

        if success:
            self.show_lock_screen()
            # the accounts can be on another computer: the window does not wait
            self.start_lock_thread(self.get_user_identifier().lock_session, self._userSessionToken)

        return success

    def mark_locked(self, reason: str):
        """
            method used for refuse everything immediately, any thread can use it: the blurred screen comes just after
            (reason: "locked" or "expired", name of the text shown)

                return:
                    bool (False if nobody is connected, or if the screen is already locked)
        """
        success = False

        if self.is_screen_locked() == False:
            self._lockUserName = self.get_lock_user_name()

            if self._lockUserName != "":
                self._lockReason = reason
                success = True

        return success

    def show_lock_screen(self):
        """
            method used for show the blurred screen with the field of the password, above the window

                return:
                    bool (False if the window is not opened yet: check_lock tries again)
        """
        success = False

        if self.is_screen_locked() and self._window is not None and self._window.get_widget() is not None:
            success = True

            if self._lockScreen is None:
                texts = {name: self.get_lock_text(name) for name in self.get_element_class("LockScreen").get_texts_names()}
                screen = self.get_element_class("LockScreen")(elementName="lockScreen", lockUserName=self._lockUserName, lockMessage=self.get_lock_text(self._lockReason), lockTexts=texts, readOnly=False)
                screen.set_lock_methods(self.ask_unlock, self.leave_lock_screen, self.ask_pin_unlock)
                screen.set_blurred_widget(self._window.get_widget())
                success = self._window.show_cover(screen)

                if success:
                    self._lockScreen = screen
                    # the accounts can be on another computer: the password is shown before the answer
                    self.start_lock_thread(self.show_lock_pin, screen)

        return success

    def hide_lock_screen(self):
        """
            method used for give back the window to the user

                return:
                    None
        """
        self._lockReason = ""
        # a check of the session started before is too old, see check_user_session of GraphicInterfaceApplication
        self._unlockCount += 1
        self.on_activity()

        if self._lockScreen is not None:
            self._lockScreen = None
            self._window.hide_cover()

        self.on_unlock()

    def on_unlock(self):
        """
            method called after the return of a user, written again by an application which must show something again

                return:
                    None
        """
        pass

    def ask_unlock(self, password: str):
        """
            method called by the locked screen when the user has written its password: the check is slow, a thread does it

                return:
                    None
        """
        if self._unlockInProgress == False:
            self._unlockInProgress = True
            self._lockScreen.show_message(self.get_lock_text("checking"))
            self.start_lock_thread(self.unlock_screen, password)

    def show_lock_pin(self, screen):
        """
            method executed by a thread after show_lock_screen: the digits of the PIN code take the place of the password if the user has one
            (an expired session always needs the password)

                return:
                    bool (False if the PIN code can not be used)
        """
        canUsePin = self.get_user_identifier().can_use_pin(self._userSessionToken)

        if canUsePin:
            QtTool.call_in_window(screen.show_pin)

        return canUsePin

    def ask_pin_unlock(self, pin: str):
        """
            method called by the locked screen when the user has written its PIN code: the check is slow, a thread does it

                return:
                    None
        """
        if self._unlockInProgress == False:
            self._unlockInProgress = True
            self._lockScreen.show_message(self.get_lock_text("checking"))
            self.start_lock_thread(self.unlock_screen_with_pin, pin)

    def unlock_screen_with_pin(self, pin: str):
        """
            method executed by the thread of ask_pin_unlock: the session is unlocked, a new one is never opened with a PIN code

                return:
                    bool (False if the PIN code is refused: the reason is shown)
        """
        identifier = self.get_user_identifier()
        session = False

        try:
            session = identifier.unlock_session_with_pin(self._userSessionToken, pin)

            if session is not False:
                self.receive_unlocked_session(session)
                QtTool.call_in_window(self.hide_lock_screen)
            elif identifier.is_available() == False:
                self.show_lock_message("unavailable")
            elif identifier.can_use_pin(self._userSessionToken):
                self.show_lock_message("pinRefused")
            else:
                # too many errors, or a session closed during this time: only the password stays
                reason = "pinUnavailable" if identifier.check_session(self._userSessionToken) is False else "pinBlocked"
                self.show_lock_message(reason)
                QtTool.call_in_window(self._lockScreen.remove_pin)
        finally:
            self._unlockInProgress = False

        return session is not False

    def unlock_screen(self, password: str):
        """
            method executed by the thread of ask_unlock: the session is unlocked, or a new one is opened if it is expired

                return:
                    bool (False if the password is refused: the reason is shown)
        """
        identifier = self.get_user_identifier()
        session = False

        try:
            session = identifier.unlock_session(self._userSessionToken, password)

            if session is False and identifier.is_available() and identifier.check_session(self._userSessionToken) is False:
                session = self.open_new_session(self._lockUserName, password)

            if session is not False:
                self.receive_unlocked_session(session)
                QtTool.call_in_window(self.hide_lock_screen)
            elif identifier.is_available() == False:
                self.show_lock_message("unavailable")
            elif identifier.get_waiting_time(self._lockUserName) > 0:
                self.show_lock_message("paused", identifier.get_waiting_time(self._lockUserName))
            else:
                self.show_lock_message("refused")
        finally:
            self._unlockInProgress = False

        return session is not False

    def open_new_session(self, userName: str, password: str):
        """
            method used when the old session is expired: same user, new session
            (a visitor of the network logs in on the page of the server, not here: only the server can give a session to its browser)

                return:
                    UserSession (False if the password is refused)
        """
        session = False

        if self._userIsVisitor == False:
            session = self.get_user_identifier().login(userName, password)

        return session

    def receive_unlocked_session(self, session: UserSession):
        """
            method called by the thread of ask_unlock when the password is right, before the return of the window

                return:
                    None
        """
        self._userSessionToken = session.userSessionToken

    def show_lock_message(self, name: str, *values):
        """
            method used for change the text of the locked screen, any thread can use it

                return:
                    None
        """
        screen = self._lockScreen

        if screen is not None:
            screen.show_message(self.get_lock_text(name, *values))

    def leave_lock_screen(self):
        """
            method called by the button which connects another user: the session is closed

                return:
                    None
        """
        if self._unlockInProgress == False:
            self.start_lock_thread(self.get_user_identifier().logout, self._userSessionToken)
            self.forget_locked_user()
            self.hide_lock_screen()

    def forget_locked_user(self):
        """
            method called when the user leaves the locked screen: nobody is connected anymore

                return:
                    None
        """
        self._userSessionToken = ""

    def get_lock_text(self, name: str, *values):
        """
            method used for get a text of the locked screen, written again for another language (see GRAPHIC_LOCK_TEXTS)

                return:
                    str
        """
        return GRAPHIC_LOCK_TEXTS[name].format(*values)

    def start_lock_thread(self, method, *values):
        """
            method used for execute a work on the session without blocking the window

                return:
                    None
        """
        threading.Thread(target=method, args=values, daemon=True).start()

    """tools methods"""
    def get_user_theme_path(self):
        """
            method used for get the path of the theme chosen by the user for all the applications

                return:
                    str
        """
        return os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, GRAPHIC_THEME_FILE_NAME)
