"""extra import"""
import copy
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
from globalValues import BASIC_APPLICATION_VERSION
from globalValues import GRAPHIC_MODS_FOLDER_NAME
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
from globalValues import HOME_PAGES
from globalValues import HOME_REFRESH_INTERVAL
from globalValues import HOME_ROW_HEIGHT
from globalValues import HOME_TEXTS
from globalValues import HOME_WIDGETS_INTERVAL
from globalValues import PROCESS_ABANDONED
from globalValues import PROCESS_RUNNING
from globalValues import PROCESS_WAITING
from globalValues import SENNA_USER_FOLDER_NAME
from globalValues import TOUCH_LONG_PRESS
from globalValues import TOUCH_TAP
from globalValues import UNKNOWN_PROCESS_PID
from classes.applications.graphicApplication import *
from classes.applications.widgets.widgetClient import WidgetClient
from classes.monitors.applicationMonitor import ApplicationMonitor
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.modTools.modTool import ModTool
from classes.tools.processTools.processTool import ProcessTool
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of home application"
BASIC_CLASS_DESCRIPTION = "home page of senna: applications, widgets, mods and settings"

class HomeApplication(GraphicApplication):
    """
        home page of senna, like the one of a phone: applications, widgets, mods and settings

            the user opens it with homeLauncher.py

            pages:
                home: clock, widgets chosen by the user, applications which wait for an authorization
                applications: icons of the applications, a folder dropped on the window is copied in ~/.senna/applications
                application: author, version and state of one application, authorization, start and stop
                widgets: choice of the widgets of the first page
                mods: mods of the home page (~/.senna/home/data/mods)
                settings: full screen, side bar, main color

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
                    launch_home: method used by homeLauncher.py for open the home page until its closing (return: int (exit code of the program))
                    get_user_path: method used for get the path of a folder of senna in the folder of the user (return: str)

                text methods:
                    get_text: method used for get a text shown to the user, a daughter can write it again (example: other language) (return: str)
                    get_date_text: method used for write a date for the user (example: Mardi 29 décembre) (return: str)

                choices methods:
                    get_choices: method used for get the choices of the user, read in the data folder the first time (return: dict (see HOME_CHOICES))
                    set_choice: method used for keep a choice of the user for the next start (return: bool (False if the file can not be written: the choice is kept until the end of the program))

                window methods:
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
                    get_page_state: method used for know if a page must be created again: all the values that it shows (return: list)
                    create: method used for create an element which can be modified, replaced or not by a mod (return: GraphicElement)
                    create_list: method used for create a card with one element by line: it takes more place if it has a lot of lines (return: ElementGrid)
                    create_button: method used for create a button and choose its method (return: Button)
                    create_switch: method used for create a switch and choose its method (return: SwitchButton)

                home page methods:
                    create_home_page: method used for create the first page: the clock, the widgets, then the applications which wait for an authorization (return: None)
                    update_clock: method used for show the time, drawn again only if the text changed (return: None)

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
                    add_texts: method used for add lines of text to a card, then a long text cut in short lines (return: None)

                add methods:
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
                    set_full_screen: method called when the user changes the size of the window: the choice is kept (return: None)
                    set_side_bar: method called when the user shows or hides the side bar in the settings (return: None)
                    set_accent_color: method used for change the main color of all the graphic applications: only this value changes in the theme of the user (return: bool (False if the file of the user is not conform: it is never replaced))

                thread methods:
                    execute_in_thread: method used for a work which can be long (start, stop, copy): the window continues, and shows the result at the end (return: None)
    """

    # values which only exist in the current program, never saved
    _homeMonitor = None
    _choices = None
    _shownApplication = ""
    _lastPage = ""
    _message = {}
    _messageTime = None
    _isEnded = False

    def __init__(self, applicationDirectory: str = "", applicationName: str = "", applicationVersion: str = BASIC_APPLICATION_VERSION, applicationAuthor: str = "", applicationDescription: str = "", applicationStartFile: str = BASIC_APPLICATION_START_FILE, applicationStartsWithSenna: bool = False, id: int = 0, readOnly: bool = True, classType: str = "HomeApplication", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeApplication", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def launch_home(homeDirectory: str = ""):
        """
            method used by homeLauncher.py for open the home page until its closing
            (homeDirectory: "" for the folder .senna/home of the user)

                return:
                    int (exit code of the program)
        """
        exitCode = APPLICATION_REFUSED_CODE

        if homeDirectory == "":
            homeDirectory = HomeApplication.get_user_path(HOME_FOLDER_NAME)

        # a second home page would start the applications a second time
        record = ApplicationTool.read_process_record(homeDirectory, APPLICATION_RUNNING_FILE_NAME)

        if record == {} or ProcessTool.process_exists(record["pid"], record["identity"]) == False:
            FolderTool.create_folder(ApplicationTool.join_path(homeDirectory, APPLICATION_DATA_FOLDER_NAME), createParents=True)
            exitCode = HomeApplication(applicationDirectory=homeDirectory, applicationName=HOME_TEXTS["title"], readOnly=False).run()

        return exitCode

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
            data = JsonFileTool.read_json_file(self.get_data_path(HOME_CHOICES_FILE_NAME), defaultValue={})
            self._choices = copy.deepcopy(HOME_CHOICES)

            if self.check_attribute_type_conformity(data, dict):
                for name, value in HOME_CHOICES.items():
                    if self.check_attribute_type_conformity(data.get(name), type(value)):
                        self._choices[name] = data[name]

            self._choices["widgets"] = [name for name in self._choices["widgets"] if self.check_attribute_type_conformity(name, str)]

            # a page without icon depends on what was touched before
            if HOME_PAGES.get(self._choices["page"], "") == "":
                self._choices["page"] = HOME_CHOICES["page"]

        return self._choices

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
            success = JsonFileTool.write_json_file(self.get_data_path(HOME_CHOICES_FILE_NAME), choices)

        return success

    """window methods"""
    def create_window(self):
        """
            method used for create the window with its pages, as the user left it

                return:
                    PagedWindow
        """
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

        self.show_page(self.get_choices()["page"])
        self.repeat(self.refresh, HOME_REFRESH_INTERVAL)
        self.repeat(self.refresh_widgets, HOME_WIDGETS_INTERVAL)

        # later: the window has no widget before its opening
        QtTool.call_in_window(self.listen_drop)

    def create_monitor(self):
        """
            method used for create the monitor of the applications of the user: it starts them and starts again those which crash

                return:
                    ApplicationMonitor
        """
        directory = self.get_applications_directory()
        FolderTool.create_folder(directory, createParents=True)

        return ApplicationMonitor(monitorName="home", applicationsDirectory=directory, monitorInterval=HOME_MONITOR_INTERVAL, logFilePath=self.get_data_path(HOME_APPLICATIONS_LOG_FILE_NAME), readOnly=False)

    def get_applications_directory(self):
        """
            method used for get the folder of the applications of the user

                return:
                    str
        """
        return HomeApplication.get_user_path(HOME_APPLICATIONS_FOLDER_NAME)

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
        self.set_choice("sideBarIsVisible", window.sideBarIsVisible)

        # the message is about the last page
        if window.windowPage != self._lastPage:
            self._lastPage = window.windowPage
            self._messageTime = None

        if HOME_PAGES[window.windowPage] != "":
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
        if self._isEnded == False:
            self.refresh_clients()
            self.refresh_page(self.get_window().windowPage)

    def refresh_page(self, page: str):
        """
            method used for create again the page shown, if one of its values changed

                return:
                    None
        """
        if self._messageTime is not None and time.monotonic() - self._messageTime > HOME_MESSAGE_DURATION:
            self._messageTime = None

        # the application shown was removed from the computer
        if page == "application" and self._homeMonitor.get_application(self._shownApplication) is None:
            self.show_page("applications")
        else:
            state = self.get_page_state(page)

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
        return {
            "home": self.create_home_page,
            "applications": self.create_applications_page,
            "application": self.create_application_page,
            "widgets": self.create_widgets_page,
            "mods": self.create_mods_page,
            "settings": self.create_settings_page
        }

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

        if page == "home":
            state = [self.get_shown_widgets(), self.get_new_applications()]
        elif page == "applications":
            state = [applications, message]
        elif page == "application":
            application = self._homeMonitor.get_application(self._shownApplication)
            state = [self._shownApplication, application.applicationChecksum, self.get_application_state(self._shownApplication), self.get_choices()["widgets"].copy()]
        elif page == "widgets":
            state = [applications, self.get_choices()["widgets"].copy()]
        elif page == "mods":
            modManager = self.get_mod_manager()
            state = [[(name, modManager.get_mod(name).modChecksum) for name in modManager.modsNames], modManager.get_unauthorized_mods(), message]
        else:
            state = [self.get_window().windowIsFullScreen, self.get_window().sideBarIsVisible, GraphicElement.get_graphic_theme().get_color("accent"), message]

        return state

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
        self.open_application(card.cardTitle)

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

        grid.add_element(self.create_add_button("addApplication"))
        window.add_page_element("applications", grid)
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

                return:
                    None
        """
        if self.get_application_state(name) in ["stopped", "crashed"]:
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

        informations = self.create_list("applicationInformations", cardTitle=name, elementColumns=2)
        texts = [self.get_text("author", application.applicationAuthor or self.get_text("noAuthor")), self.get_text("version", application.applicationVersion), self.get_text("state", self.get_text(state))]
        self.add_texts(informations, "applicationText", texts, application.applicationDescription)
        window.add_page_element("application", informations)

        actions = self.create_list("applicationActions")

        if state == "unauthorized":
            # checksum: the files seen by the user now, refused if they change before the touch
            checksum = application.applicationChecksum
            actions.add_element(self.create_button("authorize", self.get_text("authorize"), lambda value: self.execute_in_thread(self._homeMonitor.authorize_application, name, checksum), buttonIsMain=True))
        else:
            if state in ["running", "waiting"]:
                actions.add_element(self.create_button("stop", self.get_text("stop"), lambda value: self.execute_in_thread(self._homeMonitor.stop_application, name), buttonIsMain=True))
            else:
                actions.add_element(self.create_button("start", self.get_text("start"), lambda value: self.execute_in_thread(self._homeMonitor.start_application, name), buttonIsMain=True))

            actions.add_element(self.create_widget_switch(name, self.get_text("widget")))
            actions.add_element(self.create_button("revoke", self.get_text("revoke"), lambda value: self.execute_in_thread(self._homeMonitor.revoke_application_authorization, name)))

        actions.add_element(self.create_button("applicationBack", self.get_text("back"), lambda value: self.show_page("applications")))
        window.add_page_element("application", actions)

    def add_texts(self, card, name: str, texts: list, longText: str):
        """
            method used for add lines of text to a card, then a long text cut in short lines

                return:
                    None
        """
        for index, text in enumerate(texts):
            card.add_element(self.create("Label", f"{name}{index}", displayText=text))

        for index, line in enumerate(textwrap.wrap(longText, HOME_LINE_LENGTH, max_lines=HOME_LINES_COUNT, placeholder=" \u2026")):
            card.add_element(self.create("Label", f"{name}Long{index}", displayText=line, labelColor="quietText"))

    """add methods"""
    def choose_folder(self):
        """
            method used for ask to the user the folder of an application or of a mod

                return:
                    None
        """
        path = QtTool.choose_folder(self.get_text("askFolder"), self.get_window().get_widget())

        if path != "":
            self.import_dropped_folders([path])

    def import_dropped_folders(self, paths: list):
        """
            method called when the user drops folders on the window: the copy can be long, a thread does it

                return:
                    None
        """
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
            # checksum: the files seen by the user now
            card.add_element(self.create_switch(f"modSwitch:{name}", self.get_text("modAuthorized"), name not in unauthorizedMods, lambda isOn, name=name, checksum=mod.modChecksum: self.authorize_mod(name, checksum, isOn)))
            window.add_page_element("mods", card)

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
        display.add_element(self.create_switch("fullScreen", self.get_text("fullScreen"), window.windowIsFullScreen, self.set_full_screen))
        display.add_element(self.create_switch("barVisible", self.get_text("barVisible"), window.sideBarIsVisible, self.set_side_bar))
        display.add_element(self.create_button("quit", self.get_text("quit"), lambda value: QtTool.call_in_window(self.close_window)))
        window.add_page_element("settings", display)

        colors = self.create("Card", "colorSettings", cardTitle=self.get_text("color"), containerColumns=3, elementColumns=2)

        for color in HOME_COLORS:
            button = self.create("IconButton", color, buttonIcon="\u25cf", buttonIconColor=color, buttonIsMain=False)

            if color == GraphicElement.get_graphic_theme().get_color("accent"):
                button.buttonIcon = "\u2714"

            button.set_change_method(self.set_accent_color)
            colors.add_element(button)

        window.add_page_element("settings", colors)

        if self._messageTime is not None:
            window.add_page_element("settings", self.create("AlertBanner", "settingsMessage", elementColumns=window.containerColumns, **self._message))

    def set_full_screen(self, isFullScreen: bool):
        """
            method called when the user changes the size of the window: the choice is kept

                return:
                    None
        """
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
                    bool (False if the file of the user is not conform: it is never replaced)
        """
        success = False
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
