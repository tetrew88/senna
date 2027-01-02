"""extra import"""
import copy
import hashlib
import os
import textwrap
import threading
import time
from datetime import datetime

"""core imports"""
from globalValues import APPLICATION_DATA_FOLDER_NAME
from globalValues import APPLICATION_REFUSED_CODE
from globalValues import APPLICATION_RUNNING_FILE_NAME
from globalValues import BASIC_APPLICATION_START_FILE
from globalValues import BYTES_ENCODING
from globalValues import BASIC_APPLICATION_VERSION
from globalValues import GRAPHIC_MODS_FOLDER_NAME
from globalValues import HOME_ACCOUNT_PAGES
from globalValues import HOME_APPLICATIONS_FOLDER_NAME
from globalValues import HOME_APPLICATIONS_LOG_FILE_NAME
from globalValues import HOME_CHOICES
from globalValues import HOME_CHOICES_FILE_NAME
from globalValues import HOME_COLORS
from globalValues import HOME_DAYS
from globalValues import HOME_FOLDER_NAME
from globalValues import HOME_ICON_FILE_NAME
from globalValues import HOME_LINES_COUNT
from globalValues import HOME_LINE_HEIGHT
from globalValues import HOME_LINE_LENGTH
from globalValues import HOME_MESSAGE_DURATION
from globalValues import HOME_MESSAGE_ICONS
from globalValues import HOME_MINIMUM_LINE_HEIGHT
from globalValues import HOME_MONITOR_INTERVAL
from globalValues import HOME_MONTHS
from globalValues import HOME_NOTIFICATION_LINES_COUNT
from globalValues import HOME_NOTIFICATIONS_COUNT
from globalValues import HOME_PAGES
from globalValues import HOME_PAGES_RIGHTS
from globalValues import HOME_REFRESH_INTERVAL
from globalValues import HOME_ROW_HEIGHT
from globalValues import HOME_SESSION_FILE_NAME
from globalValues import HOME_SESSION_INTERVAL
from globalValues import HOME_TEXTS
from globalValues import HOME_UNREAD_NOTIFICATIONS_COUNT
from globalValues import HOME_VISITORS_FOLDER_NAME
from globalValues import HOME_VISITOR_NAME
from globalValues import HOME_WIDGETS_INTERVAL
from globalValues import INTERFACE_CHOICES_FILE_NAME
from globalValues import MAX_PASSWORD_LENGTH
from globalValues import MAX_PIN_LENGTH
from globalValues import MAX_USER_NAME_LENGTH
from globalValues import MIN_PASSWORD_LENGTH
from globalValues import MIN_PIN_LENGTH
from globalValues import NOTIFICATION_LEVEL_INFORMATION
from globalValues import NOTIFICATIONS_FOLDER_NAME
from globalValues import PROCESS_ABANDONED
from globalValues import PROCESS_RUNNING
from globalValues import PROCESS_WAITING
from globalValues import SENNA_USER_FOLDER_NAME
from globalValues import SHORTCUT_KIND_APPLICATION
from globalValues import SHORTCUT_KIND_PAGE
from globalValues import SHORTCUT_KIND_SCENARIO
from globalValues import TOUCH_LONG_PRESS
from globalValues import TOUCH_TAP
from globalValues import UNKNOWN_PROCESS_PID
from globalValues import USERS_FOLDER_NAME
from globalValues import USER_CATEGORY_ADMIN
from globalValues import USER_CATEGORY_BASIC
from globalValues import USER_CATEGORY_SUPER_USER
from globalValues import USER_RIGHT_ALLOWED
from globalValues import USER_RIGHT_CHANGE_SETTINGS
from globalValues import USER_RIGHT_CUSTOMIZE_HOME
from globalValues import USER_RIGHT_ERASE_NOTIFICATIONS
from globalValues import USER_RIGHT_LAUNCH_SCENARIOS
from globalValues import USER_RIGHT_MANAGE_APPLICATIONS
from globalValues import USER_RIGHT_MANAGE_MODS
from globalValues import USER_RIGHT_MANAGE_USERS
from globalValues import USER_RIGHT_REFUSED
from globalValues import USER_RIGHT_SEE_NOTIFICATIONS
from globalValues import USER_RIGHT_USE_APPLICATIONS
from classes.applications.graphicApplication import *
from classes.applications.widgets.widgetClient import WidgetClient
from classes.interfaces.graphicInterfaces.personPages import PersonPages
from classes.interfaces.graphicInterfaces.shortcut import Shortcut
from classes.monitors.applicationMonitor import ApplicationMonitor
from classes.notifications.notification import Notification
from classes.notifications.notificationManager import NotificationManager
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.modTools.modTool import ModTool
from classes.tools.passwordTools.passwordTool import PasswordTool
from classes.tools.processTools.processTool import ProcessTool
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool
from classes.tools.timeTools.timeTool import TimeTool
from classes.tools.userTools.userTool import UserTool
from classes.users.user import User
from classes.users.userIdentifiers.userManager import UserManager

"""basic values"""
BASIC_DESCRIPTION = "instance of graphic interface application"
BASIC_CLASS_DESCRIPTION = "home page of senna: applications, widgets, mods and settings"

class GraphicInterfaceApplication(GraphicApplication):
    """
        home page of senna, like the one of a phone: applications, widgets, mods and settings

            the user opens it with graphicInterfaceLauncher.py

            pages:
                home: clock, unread notifications, widgets chosen by the user, applications which wait for an authorization
                applications: icons of the applications, a folder dropped on the window is copied in ~/.senna/applications
                application: author, version and state of one application, authorization, start and stop
                notifications, notification: messages of the applications and of the scenarios, for the SuperUser and the Admin
                widgets: choice of the widgets of the first page
                mods: mods of the home page (~/.senna/home/data/mods)
                settings: full screen, side bar, main color
                login: name and password, the other pages are hidden before it
                account: password and logout of the connected user
                users, user: management of the accounts, only for an administrator
                persons, person, personRelations, personPreferences, personAuthorizations, rightsAges: see PersonPages

            rights (see UserRightManager): by default, everybody uses the widgets, a SuperUser starts the applications, an Admin adds and authorizes them

            nothing dropped by the user is executed before his authorization, and each application stays in its own program
            the choices of the user are in data/home.json: they come back at the next start

            for another home page: write a daughter, and write again create_home_page, get_text...

            heritage:
                MainClass
                Application
                GraphicApplication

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

                home application informations (values of the sheet, see ApplicationTool):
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
                    launch_home: method used by graphicInterfaceLauncher.py for open the home page until its closing (return: int (exit code of the program))
                    create_home: method used for create the home page and its data folder (return: GraphicInterfaceApplication)
                    get_user_path: method used for get the path of a folder of senna in the folder of the user (return: str)

                text methods:
                    get_text: method used for get a text shown to the user, a daughter can write it again (example: other language) (return: str)
                    get_date_text: method used for write a date for the user (example: Mardi 29 décembre) (return: str)

                choices methods:
                    get_choices: method used for get the choices of the user, read in the data folder the first time (return: dict (see HOME_CHOICES))
                    get_first_choices: method used for get the choices before any change of the user: the ones of HOME_CHOICES, with the parameters given by the GraphicInterface of the system (return: dict)
                    set_choice: method used for keep a choice of the user for the next start (return: bool (False if the file can not be written: the choice is kept until the end of the program))
                    get_choices_path: method used for get the file which keeps the choices of the user: each visitor of the network has its own file, the one of the screen never changes (return: str)
                    read_choices: method used for read the choices written in the file, a visitor starts with the ones of the screen (return: dict ({} if there is no file, or if it is not conform))

                window methods:
                    is_in_browser: method used for know if this home page is shown to a visitor of the network, not on the screen of the computer (return: bool)
                    ask_server: method used for ask something to the server which shows this home page in a browser, see answer_window of the WebServer (return: bool)
                    create_window: method used for create the window with its pages, as the user left it (return: PagedWindow)
                    create_content: method called before the opening of the window: it starts the search of the applications, and shows the last page (return: None)
                    create_monitor: method used for create the monitor of the applications of the user: it starts them and starts again those which crash (return: ApplicationMonitor)
                    get_applications_directory: method used for get the folder of the applications of the user (return: str)
                    listen_drop: method used for receive the folders dropped on the window (return: None)
                    on_stop: method called at the end of the program: the applications continue, the next home page finds them again (return: None)

                pages methods:
                    show_page: method used for show a page with its last values (return: None)
                    on_page_change: method called when the page or the side bar changes: the choice of the user is kept (return: None)
                    ask_refresh: method used by the buttons and by the threads for show the changes: a button is never removed during its own touch (return: None)
                    refresh: method called regularly: the links with the widgets and the page shown follow the applications (return: None)
                    refresh_page: method used for create again the page shown, if one of its values changed (return: None)
                    get_page_methods: method used for get the method which creates each page (return: dict ({name of the page: method}))
                    get_pages_groups: method used for get the groups of pages written in their own file, a system adds its own ones (return: list(InterfacePages))
                    get_page_group: method used for get the group which contains a page (return: InterfacePages (None if it is a page of this class))
                    get_person_pages: method used for get the pages of the persons, opened by the buttons of the accounts (return: PersonPages)
                    get_page_state: method used for know if a page must be created again: all the values that it shows (return: list)
                    create: method used for create an element which can be modified, replaced or not by a mod (return: GraphicElement)
                    create_list: method used for create a card with one element by line: it takes more place if it has a lot of lines (return: ElementGrid)
                    create_button: method used for create a button and choose its method (return: Button)
                    create_switch: method used for create a switch and choose its method (return: SwitchButton)

                home page methods:
                    create_home_page: method used for create the first page: the clock, the widgets, then the applications which wait for an authorization (return: None)
                    update_clock: method used for show the time, drawn again only if the text changed (return: None)

                notifications methods:
                    create_notification_manager: method used for choose where the notifications are kept (return: NotificationManager)
                    get_reader_name: method used for get the name of the person in front of the screen: each account has its own unread notifications (return: str)
                    get_shown_notifications: method used for get the notifications that this person can see, the newest first (return: list(Notification))
                    get_unread_notifications: method used for get the ones that this person has not read (return: list(Notification))
                    update_notifications_count: method used for write the number of unread notifications under their icon in the side bar (return: None)
                    get_notification_date: method used for write the date of a notification: the hour, with the day if it is not today (return: str)
                    create_notification_banner: method used for create the banner of a notification, with the color of its level if it is unread (return: Banner)
                    create_notifications_page: method used for create the page of the notifications (return: None)
                    show_notification: method used for show a notification, it is read (return: None)
                    create_notification_page: method used for create the page of a notification: its complete text, its sender, its date (return: None)

                widgets methods:
                    get_shown_widgets: method used for get the widgets of the first page: chosen by the user, and whose application is authorized (return: list of str (names of the applications))
                    refresh_clients: method used for connect the home page to the applications whose widget is shown, and leave the others (return: None)
                    refresh_widgets: method called several times by second for show the last values of the widgets, if they are visible (return: None)
                    touch_waiting_widget: method called when the user touches the card of a stopped application: it is started (return: None)
                    create_widgets_page: method used for create the page where the user chooses the widgets of the first page (return: None)
                    create_widget_switch: method used for create the switch which shows or hides the widget of an application (return: SwitchButton)
                    show_widget: method used for add the widget of an application to the first page, or remove it (return: None)

                applications methods:
                    get_applications_names: method used for get the applications in the order of the alphabet (return: list of str)
                    get_new_applications: method used for get the applications that the user must look at: new, or modified (return: list of str)
                    get_application_state: method used for get the state of an application at the last check of the monitor (return: str (running, waiting, crashed, stopped or unauthorized: names of texts of HOME_TEXTS, "" if the application is unknown))
                    create_applications_page: method used for create the page of the icons, with the place where the user drops a folder (return: None)
                    create_application_icon: method used for create the icon of an application: its picture, or the first letter of its name (return: IconButton)
                    create_add_button: method used for create the button which asks a folder to the user (return: IconButton)
                    create_drop_banner: method used for create the place where the user drops a folder: it shows the result of the last one (return: Banner)
                    open_application: method called when the user touches an icon: a stopped application is started, the informations of the others are shown (return: None)
                    show_application: method used for show the informations of an application (return: None)
                    create_application_page: method used for create the page of an application: its author, its state, and what the user can do (return: None)
                    on_visitor_return: method called when a visitor comes back from an application: if its window could not be opened, its page tells it and proposes to start it on the computer (return: None)
                    add_texts: method used for add lines of text to a card, then a long text cut in short lines (return: None)

                add methods:
                    can_add_folders: method used for know if the user can add an application or a mod: an administrator, on the screen of the computer (return: bool)
                    choose_folder: method used for ask to the user the folder of an application or of a mod (return: None)
                    import_dropped_folders: method called when the user drops folders on the window: the copy can be long, a thread does it (return: None)
                    import_folders: method used for add several folders (return: bool (False if one of them is refused))
                    import_folder: method used for copy the folder of an application or of a mod in the folder of the user (return: bool (False if the folder is refused, a message tells why))
                    show_message: method used for tell a result to the user, during HOME_MESSAGE_DURATION (return: None)

                mods page methods:
                    create_mods_page: method used for create the page of the mods of the home page (return: None)
                    authorize_mod: method called when the user touches the switch of a mod: it is enabled at the next start of the home page (return: None)

                settings page methods:
                    create_settings_page: method used for create the page of the settings (return: None)
                    create_colors_card: method used for create the card where the administrator chooses the main color (return: Card)
                    set_full_screen: method called when the user changes the size of the window: the choice is kept (return: None)
                    set_side_bar: method called when the user shows or hides the side bar in the settings (return: None)
                    set_accent_color: method used for change the main color of all the graphic applications: only this value changes in the theme of the user (return: bool (False if the file of the user is not conform: it is never replaced))

                page rights methods:
                    get_pages_rights: method used for know who can see each page: one of the rights is enough, a page which is not in the dict is for everybody (return: dict ({name of the page: list of names of rights}))
                    is_page_allowed: method used for know if the connected user can see a page (return: bool)
                    update_pages: method called regularly: the bar only shows the pages that the connected user can open (return: None)
                    get_actions_rights: method written again by a system which adds actions in the shortcuts: the right needed by each one (return: dict ({name of the action: name of the right, "" for everybody}))
                    is_shortcut_allowed: method used for know if the connected user can use a shortcut: it is hidden when its right is removed, and it comes back with it (return: bool (False if the page or the action does not exist))

                login methods:
                    create_user_identifier: method used for choose who checks the accounts: here, the accounts are kept on this computer (return: UserIdentifier (None: the home page does not ask a login))
                    is_login_needed: method used for know if the login page must hide the others (return: bool)
                    has_house_password: method used for know if the visitor entered with the password of the house: there are no accounts, see get_user_identifier of the WebApplication (return: bool)
                    get_right_user: method used for get the person whose rights are checked: the one in front of the screen (return: UserSession (None: nobody has to login here, everything is allowed. False: nobody is connected))
                    execute_with_right: method used by the buttons for execute in a thread a work which needs a right (return: None)
                    load_session: method used at the start for find again the user who wanted to stay connected (return: None)
                    check_user_session: method used for follow the account of the connected user: closed session, new category... (return: None)
                    receive_checked_session: method called after each check of the session: a closed one shows the login page, or the locked screen if it is used (return: None)
                    watch_user_session: method called regularly: a thread checks the session, the answer can come from another computer (return: None)
                    end_session_check: method executed by the thread of watch_user_session (return: None)
                    set_user_session: method used for show the home page to a user who has just logged in (return: None)
                    forget_session: method used for show the login page: nobody is connected anymore (return: None)
                    show_allowed_page: method used for show the login page if nobody is connected, and leave it after the login (return: None)

                lock methods:
                    is_lock_used: method used for choose if the window is blurred when the session is locked or expired (False: the login page comes back) (return: bool)
                    change_lock_delay: method called when the user chooses after how long the screen is locked: the choice is kept (0: never) (return: bool (False if the user has not the right, or if the value is not conform))
                    get_lock_user_name: method used for get the name of the connected user, already known (return: str ("" if nobody is connected))
                    open_new_session: method used when the old session is expired: the new one has the same duration (return: UserSession (False if the password is refused))
                    receive_unlocked_session: method called when the password is right, with the current rights of the user (return: None)
                    forget_locked_user: method called when the user leaves the locked screen: the login page comes back (return: None)
                    on_unlock: method called after the return of a user: the page is shown again with its last values (return: None)

                login page methods:
                    get_field_text: method used for read a field of the page shown, a password is erased from the screen at the same time (return: str)
                    show_account_message: method used for tell a result on the pages of the accounts: it stays until the next one, a page is never created again while the user writes (return: None)
                    add_account_message: method used for add the last result to a page of the accounts (return: None)
                    create_login_page: method used for create the page which asks the name and the password, or creates the first administrator (return: None)
                    is_first_start: method used for know if the first administrator must be created, only on the computer which keeps the accounts and on its own screen (return: bool)
                    ask_login: method called by the button of the login page: the check of a password is slow, a thread does it (return: None)
                    login_user: method used for login a user on the screen of this computer (return: bool)
                    add_first_user: method used for propose the first account: the user of the computer with its password, or a name and a password chosen for senna (return: None)
                    choose_first_user: method used for choose a password for senna, in place of the one of the computer (return: None)
                    ask_system_user: method called by the button which creates the first account with the user of the computer (return: None)
                    create_system_user: method used for create the first administrator with the user of the computer: the computer checks the password, then senna only keeps its own fingerprint (return: bool)
                    ask_first_user: method called by the button which creates the first administrator (return: None)
                    create_first_user: method used for create the first administrator, then login (return: bool)
                    check_new_password: method used for check a password written two times, a message tells what is wrong (return: bool)
                    execute_account_work: method used for execute in a thread a work on the accounts, only one at the same time (return: None)

                account pages methods:
                    get_category_text: method used for show a category of users, the one of a mod is shown with its own name (return: str)
                    show_account_page: method used for show a page of the accounts, without the last message (return: None)
                    create_account_page: method used for create the page of the connected user: its password, its logout (return: None)
                    is_manager_shown: method used for know if the accounts can be managed here: by an administrator, on the computer which keeps them (return: bool)
                    logout_user: method used for close the session of the connected user (return: None)
                    ask_password_change: method called by the button which changes the password of the connected user (return: None)
                    change_user_password: method used for change the password of the connected user (return: None)
                    create_users_page: method used for create the page of all the accounts, only for an administrator (return: None)
                    ask_new_user: method called by the button which creates an account (return: None)
                    create_new_user: method used for create an account: it is Invited, its page allows to change its category (return: None)
                    show_user: method used for show the page of an account (return: None)
                    create_user_page: method used for create the page of an account: its category, its password, its removal (return: None)
                    create_user_rights_page: method used for create the page of the rights of an account: one switch for each right (return: None)
                    change_right: method called when the administrator touches the switch of a right (return: None)
                    ask_user_removal: method called by the button which removes an account: the first touch asks a confirmation (return: None)
                    ask_password_reset: method called by the button which gives a new password to an account (return: None)
                    manage_user: method used for change the account shown (return: None)
                    change_user: method executed by the thread of manage_user (return: None)
                    create_pin_card: method used for add to the page of the connected user the choice of its PIN code (return: None)
                    ask_pin_change: method called by the button which gives a PIN code to the connected user (return: None)
                    change_user_pin: method used for give a PIN code to the connected user (return: None)
                    remove_user_pin: method used for remove the PIN code of the connected user (return: None)

                thread methods:
                    execute_in_thread: method used for a work which can be long (start, stop, copy): the window continues, and shows the result at the end (return: None)
    """

    # the home page shows the other windows, not itself
    windowIsShared = False

    # values which only exist in the current program, never saved
    _homeMonitor = None
    _choices = None
    _shownApplication = ""
    _lastPage = ""
    _message = {}
    _messageTime = None
    _isEnded = False
    _userSession = False
    _sessionCheckInProgress = False
    _accountWorkInProgress = False
    _accountMessage = None
    _loginName = ""
    _loginStay = False
    _systemUserIsProposed = True
    _shownUser = ""
    _shownNotification = ""
    _removedUser = ""
    _failedApplication = ""
    _visitorName = HOME_VISITOR_NAME

    def __init__(self, applicationDirectory: str = "", applicationName: str = "", applicationVersion: str = BASIC_APPLICATION_VERSION, applicationAuthor: str = "", applicationDescription: str = "", applicationStartFile: str = BASIC_APPLICATION_START_FILE, applicationStartsWithSenna: bool = False, id: int = 0, readOnly: bool = True, classType: str = "GraphicInterfaceApplication", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "GraphicInterfaceApplication", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicApplication.__init__(self,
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

            # links with the applications whose widget is shown, and last values of each page
            self._widgetClients = {}
            self._pagesStates = {}
            self._pagesGroups = None

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def launch_home(homeDirectory: str = ""):
        """
            method used by graphicInterfaceLauncher.py for open the home page until its closing
            (homeDirectory: "" for the folder .senna/home of the user)

                return:
                    int (exit code of the program)
        """
        exitCode = APPLICATION_REFUSED_CODE

        if homeDirectory == "":
            homeDirectory = GraphicInterfaceApplication.get_user_path(HOME_FOLDER_NAME)

        # a second home page would start the applications a second time (the one of a visitor never starts them, see create_monitor)
        record = ApplicationTool.read_process_record(homeDirectory, APPLICATION_RUNNING_FILE_NAME)

        if GraphicApplication.visitorWindow is not None or record == {} or ProcessTool.process_exists(record["pid"], record["identity"]) == False:
            exitCode = GraphicInterfaceApplication.create_home(homeDirectory).run()

        return exitCode

    @staticmethod
    def create_home(homeDirectory: str):
        """
            method used for create the home page and its data folder

                return:
                    GraphicInterfaceApplication
        """
        FolderTool.create_folder(ApplicationTool.join_path(homeDirectory, APPLICATION_DATA_FOLDER_NAME), createParents=True)

        return GraphicInterfaceApplication(applicationDirectory=homeDirectory, applicationName=HOME_TEXTS["title"], readOnly=False)

    @staticmethod
    def get_user_path(name: str):
        """
            method used for get the path of a folder of senna in the folder of the user

                return:
                    str
        """
        return os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, name)

    ###methods###
    """text methods"""
    def get_text(self, name: str, *values):
        """
            method used for get a text shown to the user, a daughter can write it again (example: other language)
            (values: put in place of the {} of the text)

                return:
                    str
        """
        return HOME_TEXTS[name].format(*values)

    def get_date_text(self, date: datetime):
        """
            method used for write a date for the user (example: Mardi 29 décembre)

                return:
                    str
        """
        return f"{HOME_DAYS[date.weekday()]} {date.day} {HOME_MONTHS[date.month - 1]}"

    """choices methods"""
    def get_choices(self):
        """
            method used for get the choices of the user, read in the data folder the first time
            (a value which is not conform is replaced by the first value)

                return:
                    dict (see HOME_CHOICES)
        """
        if self._choices is None:
            data = self.read_choices()
            self._choices = self.get_first_choices()

            for name, value in HOME_CHOICES.items():
                if self.check_attribute_type_conformity(data.get(name), type(value)):
                    self._choices[name] = data[name]

            self._choices["widgets"] = [name for name in self._choices["widgets"] if self.check_attribute_type_conformity(name, str)]

            # a page without icon depends on what was touched before
            if HOME_PAGES.get(self._choices["page"], "") == "":
                self._choices["page"] = HOME_CHOICES["page"]

        return self._choices

    def get_first_choices(self):
        """
            method used for get the choices before any change of the user: the ones of HOME_CHOICES, with the parameters given by the GraphicInterface of the system

                return:
                    dict
        """
        choices = copy.deepcopy(HOME_CHOICES)
        parameters = JsonFileTool.read_json_file(self.get_data_path(INTERFACE_CHOICES_FILE_NAME), defaultValue={})

        if self.check_attribute_type_conformity(parameters, dict):
            for name, value in HOME_CHOICES.items():
                if self.check_attribute_type_conformity(parameters.get(name), type(value)):
                    choices[name] = parameters[name]

        return choices

    def set_choice(self, name: str, value):
        """
            method used for keep a choice of the user for the next start

                return:
                    bool (False if the file can not be written: the choice is kept until the end of the program)
        """
        success = True
        choices = self.get_choices()

        if choices[name] != value:
            choices[name] = value
            path = self.get_choices_path()
            FolderTool.create_folder(os.path.dirname(path), createParents=True)
            # the same user can have two browsers: only this choice changes in the file
            success = JsonFileTool.write_json_file(path, choices | self.read_choices() | {name: value})

        return success

    def get_choices_path(self):
        """
            method used for get the file which keeps the choices of the user: each visitor of the network has its own file, the one of the screen never changes
            (the name of the file is a fingerprint: a user can choose any character for its name)

                return:
                    str
        """
        path = self.get_data_path(HOME_CHOICES_FILE_NAME)

        if self.is_in_browser():
            fileName = f"{hashlib.sha256(self._visitorName.encode(BYTES_ENCODING)).hexdigest()}.json"
            path = os.path.join(self.get_data_path(HOME_VISITORS_FOLDER_NAME), fileName)

        return path

    def read_choices(self):
        """
            method used for read the choices written in the file, a visitor starts with the ones of the screen

                return:
                    dict ({} if there is no file, or if it is not conform)
        """
        path = self.get_choices_path()

        if FileTool.file_exists(path) == False:
            path = self.get_data_path(HOME_CHOICES_FILE_NAME)

        choices = JsonFileTool.read_json_file(path, defaultValue={})

        if self.check_attribute_type_conformity(choices, dict) == False:
            choices = {}

        return choices

    """window methods"""
    def is_in_browser(self):
        """
            method used for know if this home page is shown to a visitor of the network, not on the screen of the computer

                return:
                    bool
        """
        return self._webWindow is not None or self._userIsVisitor

    def ask_server(self, request: dict):
        """
            method used for ask something to the server which shows this home page in a browser, see answer_window of the WebServer

                return:
                    bool (False if the home page is on the screen, or if the server is ended)
        """
        return self._webWindow is not None and self._webWindow.ask_server(request)

    def create_window(self):
        """
            method used for create the window with its pages, as the user left it

                return:
                    PagedWindow
        """
        # before the choices: a visitor has its own ones
        if self.is_in_browser():
            self.load_session()
            self._visitorName = getattr(self._userSession, "userName", HOME_VISITOR_NAME)

        window = self.get_element_class("PagedWindow")(elementName="window", windowTitle=self.get_text("title"), windowIsFullScreen=self.get_choices()["windowIsFullScreen"], sideBarIsVisible=self.get_choices()["sideBarIsVisible"], containerSpacing=4, containerMaximumRowHeight=HOME_ROW_HEIGHT, readOnly=False)

        for name, icon in HOME_PAGES.items():
            window.add_page(name, icon)

        window.set_page_method(self.on_page_change)

        return window

    def create_content(self, window: GraphicWindow):
        """
            method called before the opening of the window: it starts the search of the applications, and shows the last page

                return:
                    None
        """
        self._homeMonitor = self.create_monitor()
        self._homeMonitor.start()

        self.load_session()
        self.show_page(self.get_choices()["page"])
        self.repeat(self.refresh, HOME_REFRESH_INTERVAL)
        self.repeat(self.watch_user_session, HOME_SESSION_INTERVAL)
        self.repeat(self.refresh_widgets, HOME_WIDGETS_INTERVAL)

        if self.is_lock_used():
            self.set_lock_delay(self.get_choices()["lockDelay"])

        # later: the window has no widget before its opening
        if self.is_in_browser() == False:
            QtTool.call_in_window(self.listen_drop)

    def create_monitor(self):
        """
            method used for create the monitor of the applications of the user: it starts them and starts again those which crash

                return:
                    ApplicationMonitor
        """
        directory = self.get_applications_directory()
        FolderTool.create_folder(directory, createParents=True)

        monitor = ApplicationMonitor(monitorName="home", applicationsDirectory=directory, monitorInterval=HOME_MONITOR_INTERVAL, logFilePath=self.get_data_path(HOME_APPLICATIONS_LOG_FILE_NAME), readOnly=False)

        # only the home page of the screen starts the applications by itself: several ones would start them several times
        monitor.set_automatic_start(self.is_in_browser() == False)

        return monitor

    def get_applications_directory(self):
        """
            method used for get the folder of the applications of the user

                return:
                    str
        """
        return GraphicInterfaceApplication.get_user_path(HOME_APPLICATIONS_FOLDER_NAME)

    def listen_drop(self):
        """
            method used for receive the folders dropped on the window

                return:
                    None
        """
        QtTool.listen_drop(self.get_window().get_widget(), self.import_dropped_folders)

    def on_stop(self):
        """
            method called at the end of the program: the applications continue, the next home page finds them again

                return:
                    None
        """
        self._isEnded = True

        for client in self._widgetClients.values():
            client.stop()

        self._widgetClients.clear()

        if self._homeMonitor is not None:
            self._homeMonitor.stop()

    """pages methods"""
    def show_page(self, name: str):
        """
            method used for show a page with its last values

                return:
                    None
        """
        self.get_window().show_page(name)
        self.on_page_change()

    def on_page_change(self):
        """
            method called when the page or the side bar changes: the choice of the user is kept

                return:
                    None
        """
        window = self.get_window()
        self.show_allowed_page()

        # the login page hides the bar: it is not a choice of the user
        if window.windowPage != "login":
            self.set_choice("sideBarIsVisible", window.sideBarIsVisible)

        # the message is about the last page
        if window.windowPage != self._lastPage:
            self._lastPage = window.windowPage
            self._messageTime = None

        if HOME_PAGES.get(window.windowPage, "") != "":
            self.set_choice("page", window.windowPage)

        self.refresh()

    def ask_refresh(self):
        """
            method used by the buttons and by the threads for show the changes: a button is never removed during its own touch

                return:
                    None
        """
        QtTool.call_in_window(self.refresh)

    def refresh(self):
        """
            method called regularly: the links with the widgets and the page shown follow the applications

                return:
                    None
        """
        # a thread can ask it after the end of the home page: nothing must be started again
        # a locked screen shows nothing: the page is created again after the password
        if self._isEnded == False and self.is_screen_locked() == False:
            self.refresh_clients()
            self.show_allowed_page()
            self.update_notifications_count()
            self.refresh_page(self.get_window().windowPage)

    def get_pages_groups(self):
        """
            method used for get the groups of pages written in their own file, a system adds its own ones

                example:
                    def get_pages_groups(self):
                        if self._pagesGroups is None:
                            lightPages = LightPages(readOnly=False)
                            lightPages.start(self)
                            self._pagesGroups = [*GraphicInterfaceApplication.get_pages_groups(self), lightPages]

                        return self._pagesGroups

                return:
                    list(InterfacePages)
        """
        if self._pagesGroups is None:
            personPages = self.get_class_registry().get_class("PersonPages")(readOnly=False)
            personPages.start(self)
            self._pagesGroups = [personPages]

        return self._pagesGroups

    def get_page_group(self, page: str):
        """
            method used for get the group which contains a page

                return:
                    InterfacePages (None if it is a page of this class)
        """
        pageGroup = None

        for group in self.get_pages_groups():
            if page in group.get_page_methods():
                pageGroup = group

        return pageGroup

    def refresh_page(self, page: str):
        """
            method used for create again the page shown, if one of its values changed

                return:
                    None
        """
        if self._messageTime is not None and time.monotonic() - self._messageTime > HOME_MESSAGE_DURATION:
            self._messageTime = None

        pageGroup = self.get_page_group(page)

        # what the page shows was removed
        if pageGroup is not None and pageGroup.get_replacement_page(page) != "":
            self.show_page(pageGroup.get_replacement_page(page))
        # the application shown was removed from the computer
        elif page == "application" and self._homeMonitor.get_application(self._shownApplication) is None:
            self.show_page("applications")
        elif page in ["user", "userRights"] and self.get_user_identifier().get_user(self._shownUser) is None:
            self.show_page("users")
        # removed by another user, or too old
        elif page == "notification" and self.get_notification_manager().get_notification(self._shownNotification) is None:
            self.show_page("notifications")
        else:
            state = [self.get_page_state(page), [right.userRightName for right in self.get_right_manager().get_rights() if self.is_allowed(right.userRightName)]]

            if self._pagesStates.get(page) != state:
                self._pagesStates[page] = state
                self.get_window().clear_page(page)
                self.get_page_methods()[page]()

            if page == "home":
                self.update_clock()

    def get_page_methods(self):
        """
            method used for get the method which creates each page

                return:
                    dict ({name of the page: method})
        """
        methods = {
            "home": self.create_home_page,
            "applications": self.create_applications_page,
            "application": self.create_application_page,
            "notifications": self.create_notifications_page,
            "notification": self.create_notification_page,
            "widgets": self.create_widgets_page,
            "mods": self.create_mods_page,
            "settings": self.create_settings_page,
            "login": self.create_login_page,
            "account": self.create_account_page,
            "users": self.create_users_page,
            "user": self.create_user_page,
            "userRights": self.create_user_rights_page
        }

        for group in self.get_pages_groups():
            methods.update(group.get_page_methods())

        return methods

    def get_page_state(self, page: str):
        """
            method used for know if a page must be created again: all the values that it shows

                return:
                    list
        """
        applications = [(name, self.get_application_state(name)) for name in self.get_applications_names()]
        message = None

        if self._messageTime is not None:
            message = self._message

        if self.get_page_group(page) is not None:
            state = self.get_page_group(page).get_page_state(page)
        elif page == "home":
            state = [self.get_shown_widgets(), self.get_new_applications(), [(notification.uuid, self.get_notification_date(notification)) for notification in self.get_unread_notifications()]]
        elif page == "notifications":
            state = [(notification.uuid, notification.is_read(self.get_reader_name()), self.get_notification_date(notification)) for notification in self.get_shown_notifications()]
        elif page == "notification":
            state = [self._shownNotification]
        elif page == "applications":
            state = [applications, message]
        elif page == "application":
            application = self._homeMonitor.get_application(self._shownApplication)
            state = [self._shownApplication, self._failedApplication, application.applicationChecksum, self.get_application_state(self._shownApplication), self.get_choices()["widgets"].copy()]
        elif page == "widgets":
            state = [applications, self.get_choices()["widgets"].copy()]
        elif page == "mods":
            modManager = self.get_mod_manager()
            state = [[(name, modManager.get_mod(name).modChecksum) for name in modManager.modsNames], modManager.get_unauthorized_mods(), message]
        elif page == "login":
            state = [self.get_user_identifier().is_available(), self.is_first_start(), self._systemUserIsProposed, self._accountMessage]
        elif page == "account":
            state = [getattr(self._userSession, "userName", ""), getattr(self._userSession, "userCategory", ""), self.get_person_pages().get_own_person(), self._accountMessage]
        elif page == "users":
            state = [[(user.userName, user.userCategory) for user in self.get_user_identifier().get_users() or []], self._accountMessage]
        elif page in ["user", "userRights"]:
            user = self.get_user_identifier().get_user(self._shownUser)
            # the rights also change with the age of the person
            state = [user.to_dict(), user.userAge, self.get_user_identifier().get_user_rights(user), self._removedUser, self._accountMessage]
        else:
            state = [self.get_window().windowIsFullScreen, self.get_window().sideBarIsVisible, GraphicElement.get_graphic_theme().get_color("accent"), message]

        return state

    def get_person_pages(self):
        """
            method used for get the pages of the persons, opened by the buttons of the accounts

                return:
                    PersonPages
        """
        return self.get_page_group("personPreferences")

    def create(self, className: str, name: str, **values):
        """
            method used for create an element which can be modified, replaced or not by a mod

                return:
                    GraphicElement
        """
        return self.get_element_class(className)(elementName=name, readOnly=False, **values)

    def create_list(self, name: str, **values):
        """
            method used for create a card with one element by line: it takes more place if it has a lot of lines

                return:
                    ElementGrid
        """
        return self.create("ElementGrid", name, containerColumns=1, containerSpacing=8, containerRowHeight=HOME_MINIMUM_LINE_HEIGHT, containerMaximumRowHeight=HOME_LINE_HEIGHT, **values)

    def create_button(self, name: str, text: str, method, **values):
        """
            method used for create a button and choose its method

                return:
                    Button
        """
        button = self.create("Button", name, inputText=text, **values)
        button.set_change_method(method)

        return button

    def create_switch(self, name: str, text: str, isOn: bool, method):
        """
            method used for create a switch and choose its method

                return:
                    SwitchButton
        """
        switch = self.create("SwitchButton", name, inputText=text, switchIsOn=isOn)
        switch.set_change_method(method)

        return switch

    """home page methods"""
    def create_home_page(self):
        """
            method used for create the first page: the clock, the widgets, then the applications which wait for an authorization

                return:
                    None
        """
        window = self.get_window()
        clock = self.create("Card", "clock", cardLightColor="secondAccent", containerColumns=1)
        clock.add_element(self.create("Label", "clockTime", labelSize="bigText", labelIsBold=True, labelAlignment="center"))
        window.add_page_element("home", clock)
        unreadNotifications = self.get_unread_notifications()

        for notification in unreadNotifications[:HOME_UNREAD_NOTIFICATIONS_COUNT]:
            window.add_page_element("home", self.create_notification_banner(notification))

        if len(unreadNotifications) > HOME_UNREAD_NOTIFICATIONS_COUNT:
            button = self.create_button("moreNotifications", self.get_text("notificationsMore", len(unreadNotifications) - HOME_UNREAD_NOTIFICATIONS_COUNT), lambda value: self.show_page("notifications"))
            card = self.create_list("moreNotificationsCard", cardTitle=self.get_text("notifications"))
            card.add_element(button)
            window.add_page_element("home", card)

        for name in self.get_shown_widgets():
            card = self.create("ApplicationWidget", f"widget:{name}", cardTitle=name)
            card.set_widget_client(self._widgetClients.get(name))
            card.set_waiting_method(self.touch_waiting_widget)
            window.add_page_element("home", card)

        for name in self.get_new_applications():
            banner = self.create("AlertBanner", f"alert:{name}", bannerTitle=self.get_text("changed"), displayText=self.get_text("changedText", name), elementColumns=2)
            # name=name: the name of this turn, not the one of the last turn
            banner.isTouchable = True
            banner.set_gesture_method(TOUCH_TAP, lambda element, name=name: self.show_application(name))
            window.add_page_element("home", banner)

        if self.is_allowed(USER_RIGHT_CUSTOMIZE_HOME):
            card = self.create("Card", "addWidgetCard", containerColumns=1)
            button = self.create("IconButton", "addWidget", buttonIcon="+", inputText=self.get_text("addWidget"))
            button.set_change_method(lambda value: self.show_page("widgets"))
            card.add_element(button)
            window.add_page_element("home", card)

        self.refresh_widgets()

    def update_clock(self):
        """
            method used for show the time, drawn again only if the text changed

                return:
                    None
        """
        date = TimeTool.get_current_datetime().astimezone()
        texts = {"clock": ("cardTitle", self.get_date_text(date)), "clockTime": ("displayText", date.strftime("%H:%M"))}

        for name, (attribute, text) in texts.items():
            element = self.get_element(name)

            if element is not None and getattr(element, attribute) != text:
                setattr(element, attribute, text)

    """notifications methods"""
    def create_notification_manager(self):
        """
            method used for choose where the notifications are kept: here, in the folder of the user of the computer
            (the applications, the scenarios and the home pages shown in a browser use the same folder)

                return:
                    NotificationManager
        """
        return NotificationManager.create_computer_manager(GraphicInterfaceApplication.get_user_path(NOTIFICATIONS_FOLDER_NAME))

    def get_reader_name(self):
        """
            method used for get the name of the person in front of the screen: each account has its own unread notifications
            (without account, everybody shares the same name)

                return:
                    str
        """
        return getattr(self._userSession, "userName", HOME_VISITOR_NAME)

    def get_shown_notifications(self):
        """
            method used for get the notifications that this person can see, the newest first: none without the right to see them

                return:
                    list(Notification)
        """
        notifications = []

        if self.is_allowed(USER_RIGHT_SEE_NOTIFICATIONS):
            notifications = self.get_notification_manager().get_notifications()

        return notifications

    def get_unread_notifications(self):
        """
            method used for get the notifications that this person has not read, the newest first

                return:
                    list(Notification)
        """
        return [notification for notification in self.get_shown_notifications() if notification.is_read(self.get_reader_name()) == False]

    def update_notifications_count(self):
        """
            method used for write the number of unread notifications under their icon in the side bar, visible from all the pages

                return:
                    None
        """
        count = len(self.get_unread_notifications())
        text = ""

        if count > 0:
            text = str(count)

        self.get_window().set_page_text("notifications", text)

    def get_notification_date(self, notification: Notification):
        """
            method used for write the date of a notification: the hour, with the day if it is not today

                return:
                    str
        """
        date = notification.instantiationDatetime.astimezone()
        text = date.strftime("%H:%M")

        if date.date() != TimeTool.get_current_datetime().astimezone().date():
            text = date.strftime("%d/%m %H:%M")

        return text

    def create_notification_banner(self, notification: Notification):
        """
            method used for create the banner of a notification: the color of its level if it is unread, a quiet color after
            (a touch shows its complete text)

                return:
                    Banner
        """
        level = notification.notificationLevel
        title = notification.notificationTitle
        values = {"bannerIcon": HOME_MESSAGE_ICONS[level], "displayText": self.get_notification_date(notification), "elementColumns": 2}

        if notification.notificationCount > 1:
            title = self.get_text("notificationRepeated", title, notification.notificationCount)

        if notification.notificationText != "":
            # only the first line: the other ones are on the page of the notification
            values["displayText"] = f"{values['displayText']} - {notification.notificationText.splitlines()[0]}"

        if notification.is_read(self.get_reader_name()):
            banner = self.create("Banner", f"notification:{notification.uuid}", bannerTitle=title, bannerColor="quietText", **values)
        elif level == NOTIFICATION_LEVEL_INFORMATION:
            banner = self.create("Banner", f"notification:{notification.uuid}", bannerTitle=title, **values)
        else:
            banner = self.create("AlertBanner", f"notification:{notification.uuid}", bannerTitle=title, alertLevel=level, **values)

        banner.isTouchable = True
        banner.set_gesture_method(TOUCH_TAP, lambda element: self.show_notification(notification.uuid))

        return banner

    def create_notifications_page(self):
        """
            method used for create the page of the notifications, the newest first

                return:
                    None
        """
        window = self.get_window()
        notifications = self.get_shown_notifications()
        actions = self.create_list("notificationsActions", cardTitle=self.get_text("notifications"), elementColumns=window.containerColumns)

        if notifications == []:
            actions.add_element(self.create("Label", "noNotification", displayText=self.get_text("noNotification"), labelColor="quietText"))

        if self.get_unread_notifications() != []:
            readerName = self.get_reader_name()
            actions.add_element(self.create_button("readNotifications", self.get_text("notificationsRead"), lambda value: self.execute_in_thread(self.get_notification_manager().read_notifications, readerName), buttonIsMain=True))

        # they disappear for everybody
        if notifications != [] and self.is_allowed(USER_RIGHT_ERASE_NOTIFICATIONS):
            actions.add_element(self.create_button("eraseNotifications", self.get_text("notificationsErase"), lambda value: self.execute_with_right(USER_RIGHT_ERASE_NOTIFICATIONS, self.get_notification_manager().remove_notifications)))

        window.add_page_element("notifications", actions)

        for notification in notifications[:HOME_NOTIFICATIONS_COUNT]:
            banner = self.create_notification_banner(notification)
            banner.update({"elementName": f"read:{notification.uuid}", "elementColumns": window.containerColumns})
            window.add_page_element("notifications", banner)

    def show_notification(self, notificationUuid: str):
        """
            method used for show a notification: the person in front of the screen has read it

                return:
                    None
        """
        self._shownNotification = notificationUuid
        self.execute_in_thread(self.get_notification_manager().read_notification, notificationUuid, self.get_reader_name())
        self.show_page("notification")

    def create_notification_page(self):
        """
            method used for create the page of a notification: its complete text, its sender, its date

                return:
                    None
        """
        notification = self.get_notification_manager().get_notification(self._shownNotification)
        window = self.get_window()
        card = self.create_list("notificationCard", cardTitle=notification.notificationTitle, elementColumns=2)
        texts = [self.get_text("notificationDate", self.get_notification_date(notification))]

        if notification.notificationSender != "":
            texts.append(self.get_text("notificationFrom", notification.notificationSender))

        if notification.notificationCount > 1:
            texts.append(self.get_text("notificationTimes", notification.notificationCount))

        self.add_texts(card, "notificationText", texts, notification.notificationText, HOME_NOTIFICATION_LINES_COUNT)
        window.add_page_element("notification", card)

        actions = self.create_list("notificationActions")
        actions.add_element(self.create_button("notificationBack", self.get_text("back"), lambda value: self.show_page("notifications"), buttonIsMain=True))
        actions.add_element(self.create_button("eraseNotification", self.get_text("notificationErase"), lambda value: self.execute_in_thread(self.get_notification_manager().remove_notification, notification.uuid)))
        window.add_page_element("notification", actions)

    """widgets methods"""
    def get_shown_widgets(self):
        """
            method used for get the widgets of the first page: chosen by the user, and whose application is authorized

                return:
                    list of str (names of the applications)
        """
        return [name for name in self.get_choices()["widgets"] if self.get_application_state(name) not in ["", "unauthorized"]]

    def refresh_clients(self):
        """
            method used for connect the home page to the applications whose widget is shown, and leave the others

                return:
                    None
        """
        names = self.get_shown_widgets()

        for name in list(self._widgetClients):
            if name not in names:
                self.execute_in_thread(self._widgetClients.pop(name).stop)

        for name in names:
            if name not in self._widgetClients:
                client = WidgetClient(applicationDirectory=self._homeMonitor.get_application(name).applicationDirectory, readOnly=False)
                client.start()
                self._widgetClients[name] = client

    def refresh_widgets(self):
        """
            method called several times by second for show the last values of the widgets, if they are visible

                return:
                    None
        """
        if self.get_window().windowPage == "home":
            for name in self._widgetClients:
                card = self.get_element(f"widget:{name}")

                if card is not None:
                    text = self.get_text("touchToStart", name)

                    if self.get_application_state(name) == "running":
                        text = self.get_text("noWidget", name)

                    if card.waitingText != text:
                        card.waitingText = text

                    # the size of the card depends on the widget
                    if card.refresh():
                        self.get_window().place_elements()

    def touch_waiting_widget(self, card):
        """
            method called when the user touches the card of a stopped application: it is started

                return:
                    None
        """
        name = card.cardTitle

        # the widget is the one of the application in progress on the computer, not of a window opened in a browser
        if self.is_in_browser() and self.is_allowed(USER_RIGHT_USE_APPLICATIONS) and self.get_application_state(name) in ["stopped", "crashed"]:
            self.execute_in_thread(self._homeMonitor.start_application, name)
        elif self.is_in_browser():
            self.show_application(name)
        else:
            self.open_application(name)

    def create_widgets_page(self):
        """
            method used for create the page where the user chooses the widgets of the first page

                return:
                    None
        """
        card = self.create_list("widgetsCard", cardTitle=self.get_text("widgets"), elementColumns=2)

        for name in self.get_applications_names():
            if self.get_application_state(name) != "unauthorized":
                card.add_element(self.create_widget_switch(name, name))

        card.add_element(self.create_button("widgetsBack", self.get_text("back"), lambda value: self.show_page("home")))
        self.get_window().add_page_element("widgets", card)

    def create_widget_switch(self, name: str, text: str):
        """
            method used for create the switch which shows or hides the widget of an application

                return:
                    SwitchButton
        """
        return self.create_switch(f"widgetSwitch:{name}", text, name in self.get_choices()["widgets"], lambda isOn: self.show_widget(name, isOn))

    def show_widget(self, name: str, isShown: bool):
        """
            method used for add the widget of an application to the first page, or remove it

                return:
                    None
        """
        if self.check_right(USER_RIGHT_CUSTOMIZE_HOME):
            widgets = [widgetName for widgetName in self.get_choices()["widgets"] if widgetName != name]

            if isShown:
                widgets.append(name)

            self.set_choice("widgets", widgets)

        self.ask_refresh()

    """applications methods"""
    def get_applications_names(self):
        """
            method used for get the applications in the order of the alphabet

                return:
                    list of str
        """
        return sorted(self._homeMonitor.get_application_names(), key=str.lower)

    def get_new_applications(self):
        """
            method used for get the applications that the user must look at: new, or modified

                return:
                    list of str
        """
        return sorted(self._homeMonitor.get_unauthorized_applications(), key=str.lower)

    def get_application_state(self, name: str):
        """
            method used for get the state of an application at the last check of the monitor

                return:
                    str (running, waiting, crashed, stopped or unauthorized: names of texts of HOME_TEXTS, "" if the application is unknown)
        """
        state = "stopped"
        processState = self._homeMonitor.get_process_state(name)
        application = self._homeMonitor.get_application(name)

        if application is None:
            state = ""
        elif processState == PROCESS_RUNNING:
            state = "running"
        elif processState == "" and ApplicationTool.find_application_process(application.applicationDirectory) != UNKNOWN_PROCESS_PID:
            # in progress without being watched: started just before the end of the last home page, or its files changed since
            state = "running"
        elif name in self._homeMonitor.get_unauthorized_applications():
            state = "unauthorized"
        elif processState == PROCESS_WAITING:
            state = "waiting"
        elif processState == PROCESS_ABANDONED:
            state = "crashed"

        return state

    def create_applications_page(self):
        """
            method used for create the page of the icons, with the place where the user drops a folder

                return:
                    None
        """
        window = self.get_window()
        grid = self.create("ElementGrid", "applicationsGrid", cardTitle=self.get_text("applications"), elementColumns=window.containerColumns)
        states = self.create_list("applicationsStates", cardTitle=self.get_text("inProgress"))

        for name in self.get_applications_names():
            grid.add_element(self.create_application_icon(name))

            if self.get_application_state(name) == "running":
                states.add_element(self.create("StatusLight", f"running:{name}", displayText=name))

        if states.get_elements() == {}:
            states.add_element(self.create("Label", "noInProgress", displayText=self.get_text("noInProgress"), labelColor="quietText"))

        if self.can_add_folders():
            grid.add_element(self.create_add_button("addApplication"))
        window.add_page_element("applications", grid)

        if self.can_add_folders():
            window.add_page_element("applications", self.create_drop_banner("applicationsDrop", self.get_text("drop")))

        window.add_page_element("applications", states)

    def create_application_icon(self, name: str):
        """
            method used for create the icon of an application: its picture, or the first letter of its name
            (a short touch opens it, a long touch shows its informations)

                return:
                    IconButton
        """
        state = self.get_application_state(name)
        picturePath = os.path.join(self._homeMonitor.get_application(name).applicationDirectory, HOME_ICON_FILE_NAME)
        icon = self.create("IconButton", f"application:{name}", inputText=name, buttonIcon=name[0].upper(), buttonIsMain=state == "running")

        if state in ["unauthorized", "crashed"]:
            icon.update({"buttonIcon": "\u26a0", "buttonIconColor": "warning"})
        elif FileTool.file_exists(picturePath):
            icon.buttonPicturePath = picturePath

        icon.set_change_method(lambda value: self.open_application(name))
        icon.set_gesture_method(TOUCH_LONG_PRESS, lambda element: self.show_application(name))

        return icon

    def create_add_button(self, name: str):
        """
            method used for create the button which asks a folder to the user

                return:
                    IconButton
        """
        button = self.create("IconButton", name, buttonIcon="+", inputText=self.get_text("add"))
        # later: the button is released before the opening of the window of the system
        button.set_change_method(lambda value: QtTool.call_in_window(self.choose_folder))

        return button

    def create_drop_banner(self, name: str, title: str):
        """
            method used for create the place where the user drops a folder: it shows the result of the last one

                return:
                    Banner
        """
        if self._messageTime is None:
            banner = self.create("Banner", name, bannerIcon="\u2193", bannerTitle=title, displayText=self.get_text("dropText"), elementColumns=2)
        else:
            banner = self.create("AlertBanner", name, elementColumns=2, **self._message)

        return banner

    def open_application(self, name: str):
        """
            method called when the user touches an icon: a stopped application is started, the informations of the others are shown
            (in a browser, an authorized application is opened in this browser, even if it is in progress on the computer)

                return:
                    None
        """
        if self.is_in_browser() and self.get_application_state(name) not in ["", "unauthorized"] and self.is_allowed(USER_RIGHT_USE_APPLICATIONS):
            self._failedApplication = ""
            self.ask_server({"kind": "open", "application": os.path.basename(self._homeMonitor.get_application(name).applicationDirectory)})
        elif self.get_application_state(name) in ["stopped", "crashed"] and self.is_allowed(USER_RIGHT_USE_APPLICATIONS):
            self.execute_in_thread(self._homeMonitor.start_application, name)
        else:
            self.show_application(name)

    def show_application(self, name: str):
        """
            method used for show the informations of an application

                return:
                    None
        """
        self._shownApplication = name
        self.show_page("application")

    def create_application_page(self):
        """
            method used for create the page of an application: its author, its state, and what the user can do

                return:
                    None
        """
        name = self._shownApplication
        application = self._homeMonitor.get_application(name)
        state = self.get_application_state(name)
        window = self.get_window()

        if state == "unauthorized":
            window.add_page_element("application", self.create("AlertBanner", "applicationAlert", bannerTitle=self.get_text("unauthorized"), displayText=self.get_text("unauthorizedText"), elementColumns=window.containerColumns))

        if self._failedApplication == name:
            window.add_page_element("application", self.create("AlertBanner", "applicationFailed", bannerTitle=self.get_text("openFailed"), displayText=self.get_text("openFailedText"), elementColumns=window.containerColumns))

        informations = self.create_list("applicationInformations", cardTitle=name, elementColumns=2)
        texts = [self.get_text("author", application.applicationAuthor or self.get_text("noAuthor")), self.get_text("version", application.applicationVersion), self.get_text("state", self.get_text(state))]
        self.add_texts(informations, "applicationText", texts, application.applicationDescription)
        window.add_page_element("application", informations)

        actions = self.create_list("applicationActions")

        if state == "unauthorized" and self.is_allowed(USER_RIGHT_MANAGE_APPLICATIONS):
            # checksum: the files seen by the user now, refused if they change before the touch
            checksum = application.applicationChecksum
            actions.add_element(self.create_button("authorize", self.get_text("authorize"), lambda value: self.execute_with_right(USER_RIGHT_MANAGE_APPLICATIONS, self._homeMonitor.authorize_application, name, checksum), buttonIsMain=True))
        elif state != "unauthorized" and self.is_allowed(USER_RIGHT_USE_APPLICATIONS):
            startText = self.get_text("start")

            if self.is_in_browser():
                startText = self.get_text("startOnComputer")
                actions.add_element(self.create_button("openApplication", self.get_text("openApplication"), lambda value: self.open_application(name)))

            if state in ["running", "waiting"]:
                actions.add_element(self.create_button("stop", self.get_text("stop"), lambda value: self.execute_with_right(USER_RIGHT_USE_APPLICATIONS, self._homeMonitor.stop_application, name), buttonIsMain=True))
            else:
                actions.add_element(self.create_button("start", startText, lambda value: self.execute_with_right(USER_RIGHT_USE_APPLICATIONS, self._homeMonitor.start_application, name), buttonIsMain=True))

        if state != "unauthorized" and self.is_allowed(USER_RIGHT_CUSTOMIZE_HOME):
            actions.add_element(self.create_widget_switch(name, self.get_text("widget")))

        if state != "unauthorized" and self.is_allowed(USER_RIGHT_MANAGE_APPLICATIONS):
            actions.add_element(self.create_button("revoke", self.get_text("revoke"), lambda value: self.execute_with_right(USER_RIGHT_MANAGE_APPLICATIONS, self._homeMonitor.revoke_application_authorization, name)))

        actions.add_element(self.create_button("applicationBack", self.get_text("back"), lambda value: self.show_page("applications")))
        window.add_page_element("application", actions)

    def on_visitor_return(self, applicationName: str, isFailed: bool):
        """
            method called when a visitor comes back from an application: if its window could not be opened, its page tells it and proposes to start it on the computer

                return:
                    None
        """
        if isFailed:
            for name in self.get_applications_names():
                if os.path.basename(self._homeMonitor.get_application(name).applicationDirectory) == applicationName:
                    self._failedApplication = name
                    self.show_application(name)

    def add_texts(self, card, name: str, texts: list, longText: str, linesCount: int = HOME_LINES_COUNT):
        """
            method used for add lines of text to a card, then a long text cut in short lines

                return:
                    None
        """
        for index, text in enumerate(texts):
            card.add_element(self.create("Label", f"{name}{index}", displayText=text))

        for index, line in enumerate(textwrap.wrap(longText, HOME_LINE_LENGTH, max_lines=linesCount, placeholder=" \u2026")):
            card.add_element(self.create("Label", f"{name}Long{index}", displayText=line, labelColor="quietText"))

    """add methods"""
    def can_add_folders(self):
        """
            method used for know if the user can add an application or a mod: an administrator, on the screen of the computer
            (a folder of this computer is never shown to a visitor of the network)

                return:
                    bool
        """
        return self.is_allowed(USER_RIGHT_MANAGE_APPLICATIONS) and self.is_allowed(USER_RIGHT_MANAGE_MODS) and self.is_in_browser() == False

    def choose_folder(self):
        """
            method used for ask to the user the folder of an application or of a mod

                return:
                    None
        """
        path = ""

        if self.can_add_folders():
            path = QtTool.choose_folder(self.get_text("askFolder"), self.get_window().get_widget())

        if path != "":
            self.import_dropped_folders([path])

    def import_dropped_folders(self, paths: list):
        """
            method called when the user drops folders on the window: the copy can be long, a thread does it

                return:
                    None
        """
        # the window also receives the folders when the login page is shown
        if self.can_add_folders():
            self.execute_in_thread(self.import_folders, paths)

    def import_folders(self, paths: list):
        """
            method used for add several folders

                return:
                    bool (False if one of them is refused)
        """
        results = [self.import_folder(path) for path in paths]

        return all(results)

    def import_folder(self, path: str):
        """
            method used for copy the folder of an application or of a mod in the folder of the user
            (nothing is executed: the user must authorize it after, and an old folder is never replaced)

                return:
                    bool (False if the folder is refused, a message tells why)
        """
        success = False
        name = os.path.basename(os.path.normpath(path))
        directory = ""

        if ApplicationTool.is_application_conform(path):
            directory = self.get_applications_directory()
        elif ModTool.is_mod_conform(path):
            directory = self.get_data_path(GRAPHIC_MODS_FOLDER_NAME)

        destination = os.path.join(directory, name)

        if directory == "":
            self.show_message("failed", "failedFolder", name, "error")
        elif FolderTool.path_exists(destination):
            self.show_message("existing", "existingText", name, "warning")
        else:
            if FolderTool.folder_exists(directory) == False:
                FolderTool.create_folder(directory, createParents=True)

            success = FolderTool.copy_folder(path, destination)

            if success:
                self.show_message("copied", "copiedText", name, "good")
                self._homeMonitor.check_applications()
                self.get_mod_manager().find_mods()
            else:
                self.show_message("failed", "failedCopy", name, "error")

        return success

    def show_message(self, title: str, text: str, name: str, level: str):
        """
            method used for tell a result to the user, during HOME_MESSAGE_DURATION
            (title, text: names in HOME_TEXTS)

                return:
                    None
        """
        self._message = {"bannerTitle": self.get_text(title, name), "displayText": self.get_text(text), "alertLevel": level, "bannerIcon": HOME_MESSAGE_ICONS[level]}
        self._messageTime = time.monotonic()
        self.ask_refresh()

    """mods page methods"""
    def create_mods_page(self):
        """
            method used for create the page of the mods of the home page

                return:
                    None
        """
        window = self.get_window()
        modManager = self.get_mod_manager()
        unauthorizedMods = modManager.get_unauthorized_mods()

        for name in modManager.modsNames:
            mod = modManager.get_mod(name)
            card = self.create_list(f"mod:{name}", cardTitle=name)
            self.add_texts(card, f"modText:{name}:", [self.get_text("author", mod.modAuthor or self.get_text("noAuthor")), self.get_text("version", mod.modVersion)], mod.modDescription)

            if self.is_allowed(USER_RIGHT_MANAGE_MODS):
                # checksum: the files seen by the user now
                card.add_element(self.create_switch(f"modSwitch:{name}", self.get_text("modAuthorized"), name not in unauthorizedMods, lambda isOn, name=name, checksum=mod.modChecksum: self.authorize_mod(name, checksum, isOn)))

            window.add_page_element("mods", card)

        if self.can_add_folders():
            card = self.create("Card", "addModCard", cardTitle=self.get_text("mods"), containerColumns=1)
            card.add_element(self.create_add_button("addMod"))
            window.add_page_element("mods", card)
            window.add_page_element("mods", self.create_drop_banner("modsDrop", self.get_text("dropMod")))

        window.add_page_element("mods", self.create("Banner", "modsRestart", bannerIcon="\u21bb", bannerTitle=self.get_text("modRestart"), displayText=self.get_text("modRestartText"), elementColumns=window.containerColumns))

    def authorize_mod(self, name: str, modChecksum: str, isAuthorized: bool):
        """
            method called when the user touches the switch of a mod: it is enabled at the next start of the home page

                return:
                    None
        """
        if self.check_right(USER_RIGHT_MANAGE_MODS):
            if isAuthorized:
                self.get_mod_manager().authorize_mod(name, modChecksum)
            else:
                self.get_mod_manager().revoke_mod_authorization(name)

        self.get_mod_manager().find_mods()
        self.ask_refresh()

    """settings page methods"""
    def create_settings_page(self):
        """
            method used for create the page of the settings

                return:
                    None
        """
        window = self.get_window()
        display = self.create_list("displaySettings", cardTitle=self.get_text("display"))

        session = self._userSession

        if session is not False:
            display.add_element(self.create_button("showAccount", self.get_text("account", session.userName), lambda value: self.show_account_page("account"), buttonIsMain=True))

        if self.is_allowed(USER_RIGHT_CUSTOMIZE_HOME) and self.is_in_browser() == False:
            display.add_element(self.create_switch("fullScreen", self.get_text("fullScreen"), window.windowIsFullScreen, self.set_full_screen))

        display.add_element(self.create_switch("barVisible", self.get_text("barVisible"), window.sideBarIsVisible, self.set_side_bar))

        if self.is_in_browser():
            display.add_element(self.create_button("quit", self.get_text("logout"), lambda value: self.ask_server({"kind": "logout"})))
        elif self.is_allowed(USER_RIGHT_CHANGE_SETTINGS):
            display.add_element(self.create_button("quit", self.get_text("quit"), lambda value: QtTool.call_in_window(self.close_window)))

        window.add_page_element("settings", display)

        if self.is_allowed(USER_RIGHT_CHANGE_SETTINGS):
            window.add_page_element("settings", self.create_colors_card())

        if self._messageTime is not None:
            window.add_page_element("settings", self.create("AlertBanner", "settingsMessage", elementColumns=window.containerColumns, **self._message))

    def create_colors_card(self):
        """
            method used for create the card where the administrator chooses the main color

                return:
                    Card
        """
        colors = self.create("Card", "colorSettings", cardTitle=self.get_text("color"), containerColumns=3, elementColumns=2)

        for color in HOME_COLORS:
            button = self.create("IconButton", color, buttonIcon="\u25cf", buttonIconColor=color, buttonIsMain=False)

            if color == GraphicElement.get_graphic_theme().get_color("accent"):
                button.buttonIcon = "\u2714"

            button.set_change_method(self.set_accent_color)
            colors.add_element(button)

        return colors

    def set_full_screen(self, isFullScreen: bool):
        """
            method called when the user changes the size of the window: the choice is kept

                return:
                    None
        """
        if self.check_right(USER_RIGHT_CUSTOMIZE_HOME):
            window = self.get_window()
            window.windowIsFullScreen = isFullScreen
            self.set_choice("windowIsFullScreen", isFullScreen)
            QtTool.show_widget(window.get_widget(), isFullScreen)

    def set_side_bar(self, isVisible: bool):
        """
            method called when the user shows or hides the side bar in the settings

                return:
                    None
        """
        self.get_window().show_side_bar(isVisible)
        self.set_choice("sideBarIsVisible", isVisible)

    def set_accent_color(self, color: str):
        """
            method used for change the main color of all the graphic applications: only this value changes in the theme of the user
            (the other applications take it at their next start)

                return:
                    bool (False if the user has not the right, or if the file of the user is not conform: it is never replaced)
        """
        success = False

        if self.check_right(USER_RIGHT_CHANGE_SETTINGS):
            path = self.get_user_theme_path()
            values = {}

            if FileTool.file_exists(path):
                values = JsonFileTool.read_json_file(path, defaultValue=None)

            if self.check_attribute_type_conformity(values, dict) and self.check_attribute_type_conformity(values.get("themeColors", {}), dict):
                values["themeColors"] = {**values.get("themeColors", {}), "accent": color}
                success = JsonFileTool.write_json_file(path, values)

            if success:
                GraphicElement.set_graphic_theme(self.create_theme())
                self.get_window().redraw_all()
            else:
                self.show_message("themeFailed", "themeFailedText", "", "error")

            self.ask_refresh()

        return success

    """page rights methods"""
    def get_pages_rights(self):
        """
            method used for know who can see each page: one of the rights is enough, a page which is not in the dict is for everybody
            (a system which adds a page writes this method again and adds its rights)

                return:
                    dict ({name of the page: list of names of rights})
        """
        return HOME_PAGES_RIGHTS.copy()

    def is_page_allowed(self, page: str):
        """
            method used for know if the connected user can see a page

                return:
                    bool
        """
        rights = self.get_pages_rights().get(page, [])

        return rights == [] or any(self.is_allowed(name) for name in rights)

    def update_pages(self):
        """
            method called regularly: the bar only shows the pages that the connected user can open

                return:
                    None
        """
        self.get_window().set_hidden_pages([page["name"] for page in self.get_window().windowPages if self.is_page_allowed(page["name"]) == False])

    def get_actions_rights(self):
        """
            method written again by a system which adds actions in the shortcuts: the right needed by each one

                return:
                    dict ({name of the action: name of the right, "" for everybody})
        """
        return {}

    def is_shortcut_allowed(self, shortcut: Shortcut):
        """
            method used for know if the connected user can use a shortcut: it is hidden when its right is removed, and it comes back with it

                return:
                    bool (False if the page or the action does not exist)
        """
        isAllowed = False

        if shortcut.shortcutKind == SHORTCUT_KIND_PAGE:
            isAllowed = self.get_window().get_page(shortcut.shortcutTarget) is not None and self.is_page_allowed(shortcut.shortcutTarget)
        elif shortcut.shortcutKind == SHORTCUT_KIND_APPLICATION:
            isAllowed = self.is_allowed(USER_RIGHT_USE_APPLICATIONS)
        elif shortcut.shortcutKind == SHORTCUT_KIND_SCENARIO:
            isAllowed = self.is_allowed(USER_RIGHT_LAUNCH_SCENARIOS)
        elif shortcut.shortcutTarget in self.get_actions_rights():
            right = self.get_actions_rights()[shortcut.shortcutTarget]
            isAllowed = right == "" or self.is_allowed(right)

        return isAllowed

    """login methods"""
    def create_user_identifier(self):
        """
            method used for choose who checks the accounts: here, the accounts are kept on this computer
            (a home page of another computer writes it again and returns a UserClient: homeAutomationSystem checks the accounts)

                return:
                    UserIdentifier (None: the home page does not ask a login)
        """
        return UserManager.create_computer_manager(GraphicInterfaceApplication.get_user_path(USERS_FOLDER_NAME))

    def is_login_needed(self):
        """
            method used for know if the login page must hide the others

                return:
                    bool
        """
        return self.get_user_identifier() is not None and self._userSession is False and self.has_house_password() == False

    def has_house_password(self):
        """
            method used for know if the visitor entered with the password of the house: there are no accounts, see get_user_identifier of the WebApplication

                return:
                    bool
        """
        return self.is_in_browser() and self._userIsVisitor == False

    def get_right_user(self):
        """
            method used for get the person whose rights are checked: the one in front of the screen, its session is already known
            (without account, everybody has all the rights on the screen, but nobody is an administrator from the network)

                return:
                    UserSession (None: nobody has to login here, everything is allowed. False: nobody is connected)
        """
        if self.is_screen_locked():
            rightUser = False
        elif self.has_house_password():
            rightUser = UserSession(userCategories=[USER_CATEGORY_SUPER_USER, USER_CATEGORY_BASIC])
        elif self.get_user_identifier() is None:
            rightUser = None
        else:
            rightUser = self._userSession

        return rightUser

    def execute_with_right(self, rightName: str, method, *values):
        """
            method used by the buttons for execute in a thread a work which needs a right: checked again, it can have been removed since the creation of the page

                return:
                    None
        """
        if self.check_right(rightName):
            self.execute_in_thread(method, *values)
        else:
            self.ask_refresh()

    def load_session(self):
        """
            method used at the start for find again the user who wanted to stay connected

                return:
                    None
        """
        if self.get_user_identifier() is not None:
            if self.is_in_browser() == False:
                self._userSessionToken = SecretKeyTool.read_secret_key(self.get_data_path(HOME_SESSION_FILE_NAME))

            self.check_user_session()

    def check_user_session(self):
        """
            method used for follow the account of the connected user: closed session, new category...

                return:
                    None
        """
        token = self._userSessionToken

        # homeAutomationSystem does not answer: nobody is disconnected because of a restart
        if token != "" and self.get_user_identifier().is_available():
            unlockCount = self._unlockCount
            session = self.get_user_session()

            # another user could have logged in during the check, or the same one could have come back
            if token == self._userSessionToken and unlockCount == self._unlockCount:
                self.receive_checked_session(session)

    def receive_checked_session(self, session: UserSession):
        """
            method called after each check of the session: a closed one shows the login page, or the locked screen if it is used
            (a visitor of the network always comes back to the login page of the server: only the server can give a session to its browser)

                return:
                    None
        """
        if session is not False:
            self._userSession = session

            if session.userSessionIsLocked and self.is_lock_used():
                self.mark_locked("locked")
                QtTool.call_in_window(self.show_lock_screen)
        elif self.is_screen_locked() or (self.is_lock_used() and self.is_in_browser() == False and self.mark_locked("expired")):
            # the name of the user is kept, nothing is allowed before its password
            QtTool.call_in_window(self.show_lock_screen)
        else:
            self._userSession = False
            self.forget_session()

    def watch_user_session(self):
        """
            method called regularly: a thread checks the session, the answer can come from another computer

                return:
                    None
        """
        if self._sessionCheckInProgress == False and self._userSessionToken != "":
            self._sessionCheckInProgress = True
            self.execute_in_thread(self.end_session_check)

    def end_session_check(self):
        """
            method executed by the thread of watch_user_session

                return:
                    None
        """
        try:
            self.check_user_session()
        finally:
            self._sessionCheckInProgress = False

    def set_user_session(self, session: UserSession, stayConnected: bool):
        """
            method used for show the home page to a user who has just logged in

                return:
                    None
        """
        self._userSession = session
        self._userSessionToken = session.userSessionToken
        self._accountMessage = None
        self.on_activity()

        if stayConnected:
            SecretKeyTool.save_secret_key(session.userSessionToken, self.get_data_path(HOME_SESSION_FILE_NAME), overwrite=True)

    def forget_session(self):
        """
            method used for show the login page: nobody is connected anymore

                return:
                    None
        """
        self._userSession = False
        self._userSessionToken = ""

        # a visitor of the network never changes the session of the screen: its browser shows the login itself
        if self.is_in_browser():
            self.ask_server({"kind": "logout"})
        else:
            FileTool.delete_file(self.get_data_path(HOME_SESSION_FILE_NAME))

    def show_allowed_page(self):
        """
            method used for show the login page if nobody is connected, and leave it after the login

                return:
                    None
        """
        window = self.get_window()

        if self.is_login_needed():
            if window.sideBarIsVisible:
                window.show_side_bar(False)

            if window.windowPage != "login":
                window.show_page("login")
        elif window.windowPage == "login":
            window.show_side_bar(self.get_choices()["sideBarIsVisible"])
            window.show_page(self.get_choices()["page"])
        elif window.windowPage in HOME_ACCOUNT_PAGES and self._userSession is False:
            # home page without accounts
            window.show_page("home")
        elif self.is_page_allowed(window.windowPage) == False:
            # the right was removed by an administrator, or another user is connected
            window.show_page("home")

        self.update_pages()

    """lock methods"""
    def is_lock_used(self):
        """
            method used for choose if the window is blurred when the session is locked or expired (False: the login page comes back)

                return:
                    bool
        """
        return False

    def change_lock_delay(self, delay: int):
        """
            method called when the user chooses after how long the screen is locked: the choice is kept (0: never)

                return:
                    bool (False if the user has not the right, or if the value is not conform)
        """
        success = self.check_right(USER_RIGHT_CHANGE_SETTINGS) and self.set_lock_delay(delay)

        if success:
            self.set_choice("lockDelay", delay)

        return success

    def get_lock_user_name(self):
        """
            method used for get the name of the connected user, already known

                return:
                    str ("" if nobody is connected)
        """
        return getattr(self._userSession, "userName", "")

    def open_new_session(self, userName: str, password: str):
        """
            method used when the old session is expired: the new one has the same duration

                return:
                    UserSession (False if the password is refused)
        """
        session = False

        if self._userIsVisitor == False:
            stayConnected = FileTool.file_exists(self.get_data_path(HOME_SESSION_FILE_NAME))
            session = self.get_user_identifier().login(userName, password, "", stayConnected)

            if session is not False:
                self.set_user_session(session, stayConnected)

        return session

    def receive_unlocked_session(self, session: UserSession):
        """
            method called when the password is right, with the current rights of the user

                return:
                    None
        """
        self._userSession = session
        self._userSessionToken = session.userSessionToken

    def forget_locked_user(self):
        """
            method called when the user leaves the locked screen: the login page comes back

                return:
                    None
        """
        self.forget_session()

    def on_unlock(self):
        """
            method called after the return of a user: the page is shown again with its last values

                return:
                    None
        """
        self.refresh()

    """login page methods"""
    def get_field_text(self, name: str, isPassword: bool = False):
        """
            method used for read a field of the page shown, a password is erased from the screen at the same time

                return:
                    str
        """
        field = self.get_element(name)
        text = field.get_input()

        if isPassword:
            field.inputValue = ""

        return text

    def show_account_message(self, title: str, text: str, level: str, *values):
        """
            method used for tell a result on the pages of the accounts: it stays until the next one, a page is never created again while the user writes

                return:
                    None
        """
        self._accountMessage = {"bannerTitle": self.get_text(title), "displayText": self.get_text(text, *values), "alertLevel": level, "bannerIcon": HOME_MESSAGE_ICONS[level]}
        self.ask_refresh()

    def add_account_message(self, page: str):
        """
            method used for add the last result to a page of the accounts

                return:
                    None
        """
        if self._accountMessage is not None:
            self.get_window().add_page_element(page, self.create("AlertBanner", f"{page}Message", elementColumns=self.get_window().containerColumns, **self._accountMessage))

    def create_login_page(self):
        """
            method used for create the page which asks the name and the password, or creates the first administrator

                return:
                    None
        """
        self.add_account_message("login")
        identifier = self.get_user_identifier()
        card = self.create_list("loginCard", cardTitle=self.get_text("login"), elementColumns=2)

        if self.is_in_browser():
            card.add_element(self.create("Label", "loginText", displayText=self.get_text("loginVisitor")))
        elif identifier.is_available() == False:
            card.add_element(self.create("Label", "loginText", displayText=self.get_text("loginUnavailable")))
        elif self.is_first_start():
            self.add_first_user(card)
        else:
            card.add_element(self.create("TextInput", "loginName", inputText=self.get_text("userName"), inputMaxLength=MAX_USER_NAME_LENGTH, inputValue=self._loginName))
            card.add_element(self.create("PasswordInput", "loginPassword", inputText=self.get_text("password"), inputMaxLength=MAX_PASSWORD_LENGTH))
            card.add_element(self.create("SwitchButton", "loginStay", inputText=self.get_text("stayConnected"), switchIsOn=self._loginStay))
            card.add_element(self.create_button("loginButton", self.get_text("loginButton"), lambda value: self.ask_login(), buttonIsMain=True))
            card.set_return_method(self.ask_login)

        self.get_window().add_page_element("login", card)

    def add_first_user(self, card: GraphicElement):
        """
            method used for propose the first account: the user of the computer with its password, or a name and a password chosen for senna

                return:
                    None
        """
        card.cardTitle = self.get_text("firstUser")
        name = UserTool.get_system_user_name()

        # a name that senna can not use is not proposed
        if UserTool.get_user_name_key(name) == "":
            name = ""

        if self._systemUserIsProposed and name != "":
            card.add_element(self.create("Label", "systemUser", displayText=self.get_text("systemUser", name)))
            card.add_element(self.create("PasswordInput", "systemPassword", inputText=self.get_text("systemPassword"), inputMaxLength=MAX_PASSWORD_LENGTH))
            card.add_element(self.create_button("createSystem", self.get_text("createUser"), lambda value: self.ask_system_user(), buttonIsMain=True))
            card.set_return_method(self.ask_system_user)
            card.add_element(self.create_button("chooseFirst", self.get_text("chooseFirst"), lambda value: self.choose_first_user()))
        else:
            card.add_element(self.create("TextInput", "firstName", inputText=self.get_text("userName"), inputMaxLength=MAX_USER_NAME_LENGTH, inputValue=name))
            card.add_element(self.create("PasswordInput", "firstPassword", inputText=self.get_text("newPassword", MIN_PASSWORD_LENGTH), inputMaxLength=MAX_PASSWORD_LENGTH))
            card.add_element(self.create("PasswordInput", "firstPasswordAgain", inputText=self.get_text("passwordAgain"), inputMaxLength=MAX_PASSWORD_LENGTH))
            card.add_element(self.create_button("createFirst", self.get_text("createUser"), lambda value: self.ask_first_user(), buttonIsMain=True))
            card.set_return_method(self.ask_first_user)

    def choose_first_user(self):
        """
            method used for choose a password for senna, in place of the one of the computer

                return:
                    None
        """
        self._systemUserIsProposed = False
        self.ask_refresh()

    def ask_system_user(self):
        """
            method called by the button which creates the first account with the user of the computer

                return:
                    None
        """
        if self._accountWorkInProgress == False:
            self.execute_account_work(self.create_system_user, self.get_field_text("systemPassword", True))

    def create_system_user(self, password: str):
        """
            method used for create the first administrator with the user of the computer: the computer checks the password, then senna only keeps its own fingerprint

                return:
                    bool
        """
        success = False

        if self.is_first_start():
            name = UserTool.get_system_user_name()
            manager = self.get_user_identifier()
            answer = manager.check_system_password(password)

            if answer is None or (answer and PasswordTool.check_password_conformity(password) == False):
                # PIN code, no password, or password too short for senna
                self._systemUserIsProposed = False
                self.show_account_message("passwordFailed", "systemFailedText", "error")
            elif answer:
                success = self.create_first_user(name, password)
            elif manager.get_waiting_time(name) > 0:
                self.show_account_message("passwordFailed", "loginPaused", "error", manager.get_waiting_time(name))
            else:
                self.show_account_message("passwordFailed", "systemRefused", "error")

        return success

    def is_first_start(self):
        """
            method used for know if the first administrator must be created, only on the computer which keeps the accounts and on its own screen

                return:
                    bool
        """
        identifier = self.get_user_identifier()

        return self.is_in_browser() == False and self.check_attribute_type_conformity(identifier, UserManager) and identifier.has_users() == False

    def ask_login(self):
        """
            method called by the button of the login page: the check of a password is slow, a thread does it

                return:
                    None
        """
        if self._accountWorkInProgress == False:
            self._loginName = self.get_field_text("loginName").strip()
            self._loginStay = self.get_element("loginStay").switchIsOn
            self.execute_account_work(self.login_user, self._loginName, self.get_field_text("loginPassword", True), self._loginStay)

    def login_user(self, userName: str, password: str, stayConnected: bool):
        """
            method used for login a user on the screen of this computer

                return:
                    bool
        """
        identifier = self.get_user_identifier()
        session = identifier.login(userName, password, "", stayConnected)

        if session is not False:
            self._loginName = ""
            self.set_user_session(session, stayConnected)
        elif identifier.is_available() == False:
            self.show_account_message("loginFailed", "loginUnavailable", "error")
        elif identifier.get_waiting_time(userName) > 0:
            self.show_account_message("loginFailed", "loginPaused", "error", identifier.get_waiting_time(userName))
        else:
            self.show_account_message("loginFailed", "loginFailedText", "error")

        return session is not False

    def ask_first_user(self):
        """
            method called by the button which creates the first administrator

                return:
                    None
        """
        if self._accountWorkInProgress == False:
            password = self.get_field_text("firstPassword", True)

            if self.check_new_password(password, self.get_field_text("firstPasswordAgain", True)):
                self.execute_account_work(self.create_first_user, self.get_field_text("firstName").strip(), password)

    def create_first_user(self, userName: str, password: str):
        """
            method used for create the first administrator, then login

                return:
                    bool
        """
        success = self.is_first_start() and self.get_user_identifier().create_first_administrator(userName, password)

        if success:
            self.login_user(userName, password, False)
        else:
            self.show_account_message("userFailed", "userFailedText", "error")

        return success

    def check_new_password(self, password: str, passwordAgain: str):
        """
            method used for check a password written two times, a message tells what is wrong

                return:
                    bool
        """
        success = False

        if password != passwordAgain:
            self.show_account_message("passwordFailed", "passwordDifferent", "error")
        elif PasswordTool.check_password_conformity(password) == False:
            self.show_account_message("passwordFailed", "passwordTooShort", "error", MIN_PASSWORD_LENGTH)
        else:
            success = True

        return success

    def execute_account_work(self, method, *values):
        """
            method used for execute in a thread a work on the accounts, only one at the same time

                return:
                    None
        """
        def work():
            try:
                method(*values)
            finally:
                self._accountWorkInProgress = False

        if self._accountWorkInProgress == False:
            self._accountWorkInProgress = True
            self.execute_in_thread(work)

    """account pages methods"""
    def get_category_text(self, category: str):
        """
            method used for show a category of users, the one of a mod is shown with its own name

                return:
                    str
        """
        text = category

        if f"category{category}" in HOME_TEXTS:
            text = self.get_text(f"category{category}")

        return text

    def show_account_page(self, page: str):
        """
            method used for show a page of the accounts, without the last message

                return:
                    None
        """
        self._accountMessage = None
        self._removedUser = ""
        self.show_page(page)

    def create_account_page(self):
        """
            method used for create the page of the connected user: its password, its logout

                return:
                    None
        """
        self.add_account_message("account")
        # kept: a thread can close the session during the creation of the page
        session = self._userSession or UserSession()
        card = self.create_list("accountCard", cardTitle=session.userName)
        card.add_element(self.create("Label", "accountCategory", displayText=self.get_category_text(session.userCategory)))

        if self.is_manager_shown():
            card.add_element(self.create_button("showUsers", self.get_text("users"), lambda value: self.show_account_page("users"), buttonIsMain=True))

            card.add_element(self.create_button("showPersons", self.get_text("persons"), lambda value: self.get_person_pages().show_page("persons"), buttonIsMain=True))

        ownPerson = self.get_person_pages().get_own_person()

        if ownPerson != "":
            card.add_element(self.create_button("ownPreferences", self.get_text("ownPreferences"), lambda value: self.get_person_pages().show_person(ownPerson, "personPreferences")))

        card.add_element(self.create_button("logout", self.get_text("logout"), lambda value: self.execute_account_work(self.logout_user)))
        card.add_element(self.create_button("accountBack", self.get_text("back"), lambda value: self.show_account_page("settings")))
        self.get_window().add_page_element("account", card)

        card = self.create_list("passwordCard", cardTitle=self.get_text("changePassword"), elementColumns=2)
        card.add_element(self.create("PasswordInput", "oldPassword", inputText=self.get_text("oldPassword"), inputMaxLength=MAX_PASSWORD_LENGTH))
        card.add_element(self.create("PasswordInput", "newPassword", inputText=self.get_text("newPassword", MIN_PASSWORD_LENGTH), inputMaxLength=MAX_PASSWORD_LENGTH))
        card.add_element(self.create("PasswordInput", "newPasswordAgain", inputText=self.get_text("passwordAgain"), inputMaxLength=MAX_PASSWORD_LENGTH))
        card.add_element(self.create_button("changePassword", self.get_text("changePassword"), lambda value: self.ask_password_change()))
        card.set_return_method(self.ask_password_change)
        self.get_window().add_page_element("account", card)

        # a PIN code only gives back a locked screen
        if self.is_lock_used():
            self.create_pin_card()

    def is_manager_shown(self):
        """
            method used for know if the accounts can be managed here: by an administrator, on the computer which keeps them

                return:
                    bool
        """
        return self.is_allowed(USER_RIGHT_MANAGE_USERS) and self.check_attribute_type_conformity(self.get_user_identifier(), UserManager)

    def logout_user(self):
        """
            method used for close the session of the connected user

                return:
                    None
        """
        self.get_user_identifier().logout(self._userSessionToken)
        self.forget_session()

    def ask_password_change(self):
        """
            method called by the button which changes the password of the connected user

                return:
                    None
        """
        if self._accountWorkInProgress == False:
            oldPassword = self.get_field_text("oldPassword", True)
            newPassword = self.get_field_text("newPassword", True)

            if self.check_new_password(newPassword, self.get_field_text("newPasswordAgain", True)):
                self.execute_account_work(self.change_user_password, oldPassword, newPassword)

    def change_user_password(self, oldPassword: str, newPassword: str):
        """
            method used for change the password of the connected user

                return:
                    None
        """
        if self.get_user_identifier().change_password(self._userSessionToken, oldPassword, newPassword):
            self.show_account_message("passwordChanged", "passwordChangedText", "good")
        else:
            self.show_account_message("passwordFailed", "passwordRefused", "error")

    def create_pin_card(self):
        """
            method used for add to the page of the connected user the choice of its PIN code

                return:
                    None
        """
        card = self.create_list("pinCard", cardTitle=self.get_text("pin"), elementColumns=2)
        card.add_element(self.create("PasswordInput", "pinPassword", inputText=self.get_text("oldPassword"), inputMaxLength=MAX_PASSWORD_LENGTH))

        for name, text in [("newPin", self.get_text("pinNew", MIN_PIN_LENGTH, MAX_PIN_LENGTH)), ("newPinAgain", self.get_text("pinAgain"))]:
            field = self.create("PasswordInput", name, inputText=text, inputMaxLength=MAX_PIN_LENGTH)
            # a keyboard drawn on the screen shows the digits
            field.isNumber = True
            card.add_element(field)

        card.add_element(self.create_button("changePin", self.get_text("pinButton"), lambda value: self.ask_pin_change()))
        card.add_element(self.create_button("removePin", self.get_text("pinRemove"), lambda value: self.execute_account_work(self.remove_user_pin)))
        card.set_return_method(self.ask_pin_change)
        self.get_window().add_page_element("account", card)

    def ask_pin_change(self):
        """
            method called by the button which gives a PIN code to the connected user

                return:
                    None
        """
        if self._accountWorkInProgress == False:
            password = self.get_field_text("pinPassword", True)
            newPin = self.get_field_text("newPin", True)

            if newPin != self.get_field_text("newPinAgain", True):
                self.show_account_message("pinFailed", "pinDifferent", "error")
            elif PasswordTool.check_pin_conformity(newPin) == False:
                self.show_account_message("pinFailed", "pinWrong", "error", MIN_PIN_LENGTH, MAX_PIN_LENGTH)
            else:
                self.execute_account_work(self.change_user_pin, password, newPin)

    def change_user_pin(self, password: str, newPin: str):
        """
            method used for give a PIN code to the connected user

                return:
                    None
        """
        if self.get_user_identifier().change_pin(self._userSessionToken, password, newPin):
            self.show_account_message("pinChanged", "pinChangedText", "good")
        else:
            self.show_account_message("pinFailed", "passwordRefused", "error")

    def remove_user_pin(self):
        """
            method used for remove the PIN code of the connected user

                return:
                    None
        """
        if self.get_user_identifier().remove_pin(self._userSessionToken):
            self.show_account_message("pinRemoved", "pinRemovedText", "good")
        else:
            self.show_account_message("pinFailed", "pinMissing", "error")

    def create_users_page(self):
        """
            method used for create the page of all the accounts, only for an administrator

                return:
                    None
        """
        self.add_account_message("users")
        card = self.create_list("usersCard", cardTitle=self.get_text("users"))

        for user in self.get_user_identifier().get_users() or []:
            card.add_element(self.create_button(f"user:{user.userName}", self.get_text("userLine", user.userName, self.get_category_text(user.userCategory)), lambda value, name=user.userName: self.show_user(name)))

        card.add_element(self.create_button("usersBack", self.get_text("back"), lambda value: self.show_account_page("account")))
        self.get_window().add_page_element("users", card)

        card = self.create_list("newUserCard", cardTitle=self.get_text("newUser"), elementColumns=2)
        card.add_element(self.create("TextInput", "newUserName", inputText=self.get_text("userName"), inputMaxLength=MAX_USER_NAME_LENGTH))
        card.add_element(self.create("PasswordInput", "newUserPassword", inputText=self.get_text("newPassword", MIN_PASSWORD_LENGTH), inputMaxLength=MAX_PASSWORD_LENGTH))
        card.add_element(self.create("PasswordInput", "newUserPasswordAgain", inputText=self.get_text("passwordAgain"), inputMaxLength=MAX_PASSWORD_LENGTH))
        card.add_element(self.create_button("createUser", self.get_text("createUser"), lambda value: self.ask_new_user(), buttonIsMain=True))
        card.set_return_method(self.ask_new_user)
        self.get_window().add_page_element("users", card)

    def ask_new_user(self):
        """
            method called by the button which creates an account

                return:
                    None
        """
        if self._accountWorkInProgress == False:
            password = self.get_field_text("newUserPassword", True)

            if self.check_new_password(password, self.get_field_text("newUserPasswordAgain", True)):
                self.execute_account_work(self.create_new_user, self.get_field_text("newUserName").strip(), password)

    def create_new_user(self, userName: str, password: str):
        """
            method used for create an account: it is Invited, its page allows to change its category

                return:
                    None
        """
        if self.check_right(USER_RIGHT_MANAGE_USERS) and self.is_manager_shown() and self.get_user_identifier().create_user(userName, password):
            self._shownUser = userName
            self.show_account_message("userCreated", "userCreatedText", "good")
        else:
            self.show_account_message("userFailed", "userFailedText", "error")

    def show_user(self, name: str):
        """
            method used for show the page of an account

                return:
                    None
        """
        self._shownUser = name
        self.show_account_page("user")

    def create_user_page(self):
        """
            method used for create the page of an account: its category, its password, its removal

                return:
                    None
        """
        self.add_account_message("user")
        user = self.get_user_identifier().get_user(self._shownUser)
        card = self.create_list("userCard", cardTitle=self._shownUser)

        for category in self.get_user_identifier().get_categories():
            card.add_element(self.create_button(f"category:{category}", self.get_category_text(category), lambda value, category=category: self.manage_user("set_user_category", category), buttonIsMain=category == user.userCategory))

        # an administrator has all the rights
        if USER_CATEGORY_ADMIN not in user.userCategories:
            card.add_element(self.create_button("showUserRights", self.get_text("userRights"), lambda value: self.show_account_page("userRights")))

        person = self.get_user_identifier().get_user_person(self._shownUser)

        if person is not None:
            card.add_element(self.create_button("showUserPerson", self.get_text("personOfUser", person.personName), lambda value: self.get_person_pages().show_person(person.uuid)))

        card.add_element(self.create_switch("userIsActive", self.get_text("userIsActive"), user.isActive, lambda isOn: self.manage_user("set_user_active", isOn)))
        text = "removeUser"

        if self._removedUser == self._shownUser:
            text = "confirmRemoveUser"

        card.add_element(self.create_button("removeUser", self.get_text(text), lambda value: self.ask_user_removal()))
        card.add_element(self.create_button("userBack", self.get_text("back"), lambda value: self.show_account_page("users")))
        self.get_window().add_page_element("user", card)

        card = self.create_list("resetCard", cardTitle=self.get_text("resetPassword"), elementColumns=2)
        card.add_element(self.create("PasswordInput", "resetPassword", inputText=self.get_text("newPassword", MIN_PASSWORD_LENGTH), inputMaxLength=MAX_PASSWORD_LENGTH))
        card.add_element(self.create("PasswordInput", "resetPasswordAgain", inputText=self.get_text("passwordAgain"), inputMaxLength=MAX_PASSWORD_LENGTH))
        card.add_element(self.create_button("resetButton", self.get_text("resetPassword"), lambda value: self.ask_password_reset()))
        card.set_return_method(self.ask_password_reset)
        self.get_window().add_page_element("user", card)

    def create_user_rights_page(self):
        """
            method used for create the page of the rights of an account: one switch for each right, a right different from the one of its category is marked

                return:
                    None
        """
        self.add_account_message("userRights")
        manager = self.get_user_identifier()
        user = manager.get_user(self._shownUser)
        userRights = manager.get_user_rights(user)
        card = self.create_list("rightsActions", cardTitle=self.get_text("userRightsOf", user.userName), elementColumns=2)
        card.add_element(self.create("Label", "rightsCategory", displayText=self.get_category_text(user.userCategory)))

        if user.userAllowedRights + user.userRefusedRights != []:
            card.add_element(self.create_button("resetRights", self.get_text("resetRights"), lambda value: self.manage_user("reset_user_rights")))

        card.add_element(self.create_button("rightsBack", self.get_text("back"), lambda value: self.show_account_page("user"), buttonIsMain=True))
        self.get_window().add_page_element("userRights", card)

        card = self.create_list("rightsCard", cardTitle=self.get_text("userRights"), elementColumns=2)

        for right in manager.get_changeable_rights(user):
            name = right.userRightName
            text = right.get_shown_text()

            if name in user.userAllowedRights + user.userRefusedRights:
                text = self.get_text("rightChanged", text)

            card.add_element(self.create_switch(f"right:{name}", text, userRights[name], lambda isOn, name=name: self.change_right(name, isOn)))

        self.get_window().add_page_element("userRights", card)

    def change_right(self, rightName: str, isAllowed: bool):
        """
            method called when the administrator touches the switch of a right

                return:
                    None
        """
        state = USER_RIGHT_REFUSED

        if isAllowed:
            state = USER_RIGHT_ALLOWED

        self.manage_user("set_user_right", rightName, state)

    def ask_user_removal(self):
        """
            method called by the button which removes an account: the first touch asks a confirmation

                return:
                    None
        """
        if self._removedUser == self._shownUser:
            self._removedUser = ""
            self.manage_user("remove_user")
        else:
            self._removedUser = self._shownUser
            self.ask_refresh()

    def ask_password_reset(self):
        """
            method called by the button which gives a new password to an account

                return:
                    None
        """
        password = self.get_field_text("resetPassword", True)

        if self.check_new_password(password, self.get_field_text("resetPasswordAgain", True)):
            self.manage_user("reset_password", password)

    def manage_user(self, action: str, *values):
        """
            method used for change the account shown
            (action: name of the method of UserManager)

                return:
                    None
        """
        self.execute_account_work(self.change_user, action, self._shownUser, *values)

    def change_user(self, action: str, userName: str, *values):
        """
            method executed by the thread of manage_user

                return:
                    None
        """
        if self.check_right(USER_RIGHT_MANAGE_USERS) and self.is_manager_shown() and getattr(self.get_user_identifier(), action)(userName, *values):
            self.show_account_message("userChanged", "userChangedText", "good")
        else:
            self.show_account_message("userFailed", "userRefused", "error")

        # the administrator can have changed its own account
        self.check_user_session()

    """thread methods"""
    def execute_in_thread(self, method, *values):
        """
            method used for a work which can be long (start, stop, copy): the window continues, and shows the result at the end

                return:
                    None
        """
        def work():
            QtTool.execute_method(method, *values)
            self.ask_refresh()

        # daemon: the end of the home page does not wait for the work
        threading.Thread(target=work, daemon=True).start()
