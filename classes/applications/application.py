"""extra import"""
import os
import signal
import threading
import time
import traceback

"""core imports"""
from globalValues import APPLICATION_FAILURE_CODE
from globalValues import APPLICATION_REFUSED_CODE
from globalValues import APPLICATION_RUNNING
from globalValues import APPLICATION_STATES
from globalValues import APPLICATION_STOP_CHECK_INTERVAL
from globalValues import APPLICATION_STOPPED
from globalValues import APPLICATION_SUCCESS_CODE
from globalValues import BASIC_APPLICATION_START_FILE
from globalValues import BASIC_APPLICATION_VERSION
from globalValues import BASIC_LOG_LEVEL
from globalValues import MAX_APPLICATION_DESCRIPTION_LENGTH
from globalValues import NOTIFICATION_LEVEL_INFORMATION
from globalValues import BACKUPS_FOLDER_NAME
from globalValues import CHILD_MODES_FOLDER_NAME
from globalValues import NOTES_FOLDER_NAME
from globalValues import NOTIFICATIONS_FOLDER_NAME
from globalValues import PROCESS_STOP_TIMEOUT
from globalValues import SENNA_USER_FOLDER_NAME
from globalValues import TIMERS_FOLDER_NAME
from globalValues import UNKNOWN_PROCESS_PID
from classes.mainClass import *
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.processTools.processTool import ProcessTool
from classes.utils.processes.applicationProcess import ApplicationProcess

"""basic values"""
BASIC_DESCRIPTION = "instance of application"
BASIC_CLASS_DESCRIPTION = "class mother of all the applications started by senna"

class Application(MainClass):
    """
        class mother of all the applications started by senna:

            the class is used in two places:
                in the file of the user (example: applications/weather/main.py): its daughter contains the code of the application
                in senna: it describes the application, authorizes it, starts it and stops it (the code of the user is never loaded in senna)

            example of application, the file main.py of the user:
                from classes.applications.application import Application

                class WeatherApplication(Application):
                    def on_start(self):
                        # wait_stop waits 60 seconds, it gives True when senna asks to stop
                        while self.wait_stop(60) == False:
                            self.write_log("the weather is read")

                    def on_stop(self):
                        self.write_log("goodbye")

            example of use in senna:
                for directory in ApplicationTool.find_applications("applications"):
                    application = Application.__init_from_directory__(directory, readOnly=False)

                    if application.is_authorized() == False:
                        # show application.applicationName, applicationAuthor... then, only if the user accepts:
                        application.authorize()

                    if application.applicationStartsWithSenna:
                        application.start()

            example with a monitor, which starts the application again if it crashes:
                monitor = ProcessMonitor(monitorName="applications", readOnly=False)
                application.watch(monitor)
                monitor.start()

            each application has its own program: if it crashes, senna continues, and if senna ends, the application continues
            (the sheet of the application and its authorization are described in ApplicationTool)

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

                application informations (values of the sheet, see ApplicationTool):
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
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    launch: method used by applicationLauncher.py for execute an application in its own program (return: int (exit code of the program))
                    __init_from_directory__: method used for initialize the class from the folder of an application (return: Application)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the computer, written in MainClass (return: Application)
                    __init_from_json__: method used for initialize the class from json value, without search on the computer, written in MainClass (return: Application)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the computer, written in MainClass (return: Application)

                check methods:
                    check_applicationDirectory_conformity: method used for check the conformity of the applicationDirectory attribute (return: bool)
                    check_applicationName_conformity: method used for check the conformity of the applicationName attribute (return: bool)
                    check_applicationVersion_conformity: method used for check the conformity of the applicationVersion attribute (return: bool)
                    check_applicationAuthor_conformity: method used for check the conformity of the applicationAuthor attribute (return: bool)
                    check_applicationDescription_conformity: method used for check the conformity of the applicationDescription attribute (return: bool)
                    check_applicationStartFile_conformity: method used for check the conformity of the applicationStartFile attribute (return: bool)
                    check_applicationStartsWithSenna_conformity: method used for check the conformity of the applicationStartsWithSenna attribute (return: bool)
                    check_applicationChecksum_conformity: method used for check the conformity of the applicationChecksum attribute (return: bool)
                    check_applicationState_conformity: method used for check the conformity of the applicationState attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_application_directory: method used by the class for set the folder of the application, and its program (return: None)

                methods written by the user in its daughter:
                    on_start: work of the application (return: None)
                    on_stop: last work of the application, before its end (return: None)
                    create_widget: method written again by the user in its daughter if its application has a widget for the home page: a small container with a few elements (return: GraphicContainer (None: no widget))

                methods used in the code of the application:
                    wait_stop: method used for wait until senna asks to the application to stop (return: bool (True if the application must stop))
                    is_stop_asked: method used for know if the application must stop (return: bool)
                    ask_stop: method used by the application for stop itself (return: None)
                    write_log: method used for write a message in the log of the application (return: bool)
                    get_data_path: method used for get the path of a file in the data folder of the application (return: str)
                    run: method used by launch for execute the application until its end (return: int (exit code of the program))
                    prepare_start: method used by run for do the work of senna before on_start (return: None)

                notifications methods:
                    send_notification: method used for show a message to the users, on the home page and in the browsers (return: bool (False if a value is not conform or if it can not be saved))
                    create_notification_manager: method used for choose where the notifications are kept (return: NotificationManager)
                    get_notification_manager: method used for get the object which keeps the notifications, created the first time (return: NotificationManager)

                notes and timers methods:
                    create_backup_manager: method used for choose where the backups are kept (return: BackupManager)
                    create_child_mode_manager: method used for choose where the limits of the children are kept (return: ChildModeManager)
                    create_note_manager: method used for choose where the notes are kept (return: NoteManager)
                    get_backup_manager: method used for get the object which keeps the backups of the choices of the users, created the first time (return: BackupManager)
                    get_child_mode_manager: method used for get the object which keeps the limits of the children, created the first time (return: ChildModeManager)
                    get_note_manager: method used for get the object which keeps the notes of the inhabitants, created the first time (return: NoteManager)
                    create_timer_manager: method used for choose where the timers are kept (return: TimerManager)
                    get_timer_manager: method used for get the object which keeps the timers, created the first time (return: TimerManager)

                widget methods:
                    start_widget: method used for give the widget of the application to the home page, if create_widget gives one (return: bool (False if the application has no widget))
                    receive_widget_change: method called when the user touches the widget on the home page: the element takes the value, then calls its changeMethod (return: None)
                    write_error: method called when a method used by an element raises an error: the application continues, the error is in the log (return: bool)
                    stop_widget: method used for remove the widget from the home page, at the end of the application (return: None)

                system methods:
                    listen_system_requests: method used by run for stop correctly when the computer asks it (return: bool)

                sheet methods:
                    get_sheet: method used for get the values of the sheet from the class (return: dict)
                    save_sheet: method used for write the values of the class in the sheet of the application (return: bool)
                    reload: method used for read again the sheet and the content of the application (return: bool)

                authorization methods:
                    is_authorized: method used for know if the exact content of the application is authorized by the user (return: bool)
                    authorize: method used for keep the authorization of the user (return: bool)
                    revoke_authorization: method used for remove the authorization (return: bool)

                application manipulation methods:
                    refresh: method used for search again the state of the application (return: bool)
                    get_state: method used for refresh and get the state of the application (return: str)
                    start: method used for start the application (return: bool)
                    stop: method used for ask to the application to stop (return: bool)
                    restart: method used for stop the application and start it again (return: bool)

                monitor methods:
                    watch: method used for give the application to a ProcessMonitor, which starts it again if it crashes (return: bool)
                    unwatch: method used for stop watching the application, it continues (return: bool)
                    is_watched: method used for know if a monitor watches the application (return: bool)

                restore methods:
                    restore_informations: method used for restore the saved informations of the class, called by __init_from_dict__ (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, applicationDirectory: str = "", applicationName: str = "", applicationVersion: str = BASIC_APPLICATION_VERSION, applicationAuthor: str = "", applicationDescription: str = "", applicationStartFile: str = BASIC_APPLICATION_START_FILE, applicationStartsWithSenna: bool = False, id: int = 0, readOnly: bool = True, classType: str = "Application", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Application", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(applicationDirectory, str):
                if ApplicationTool.check_text_conformity(applicationName):
                    if ApplicationTool.check_text_conformity(applicationVersion):
                        if ApplicationTool.check_text_conformity(applicationAuthor):
                            if ApplicationTool.check_text_conformity(applicationDescription, MAX_APPLICATION_DESCRIPTION_LENGTH):
                                if ApplicationTool.check_start_file_conformity(applicationStartFile):
                                    if self.check_attribute_type_conformity(applicationStartsWithSenna, bool):
                                        self._applicationName = applicationName
                                        self._applicationVersion = applicationVersion
                                        self._applicationAuthor = applicationAuthor
                                        self._applicationDescription = applicationDescription
                                        self._applicationStartFile = applicationStartFile
                                        self._applicationStartsWithSenna = applicationStartsWithSenna
                                        self._applicationState = APPLICATION_STOPPED
                                        self._applicationChecksum = ""
                                        self.set_application_directory(FolderTool.get_folder_path(applicationDirectory))

                                        if applicationDirectory != "":
                                            self._applicationChecksum = ApplicationTool.get_application_checksum(applicationDirectory)

                                        # monitor which watches the application, and name of the application in this monitor
                                        self._applicationMonitor = None
                                        self._applicationMonitorName = ""

                                        # link with the home page, if the application has a widget
                                        self._widgetServer = None

                                        # notifications shared by the programs of the user, see get_notification_manager
                                        self._notificationManager = None
                                        # notes and timers shared by the programs of the user, see get_note_manager and get_timer_manager
                                        self._noteManager = None
                                        self._backupManager = None
                                        self._childModeManager = None
                                        self._timerManager = None

                                        # used by the program of the application: set when the application must stop
                                        self._stopRequest = threading.Event()
                                        self._systemStopIsAsked = False
                                    else:
                                        raise TypeError("applicationStartsWithSenna must be bool")
                                else:
                                    raise TypeError("applicationStartFile must be a python file inside the folder of the application")
                            else:
                                raise TypeError("applicationDescription must be a text on one line")
                        else:
                            raise TypeError("applicationAuthor must be a short text on one line")
                    else:
                        raise TypeError("applicationVersion must be a short text on one line")
                else:
                    raise TypeError("applicationName must be a short text on one line")
            else:
                raise TypeError("applicationDirectory must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (the files of the application are not read again: restore_informations sets the informations saved)

                return:
                    list(str)
        """
        return ["applicationDirectory"]

    @staticmethod
    def launch(applicationDirectory: str, authorizedChecksum: str):
        """
            method used by applicationLauncher.py for execute an application, in its own program
            (the content is checked just before the code is loaded: files changed after the authorization are never executed)

                return:
                    int (exit code of the program: APPLICATION_SUCCESS_CODE, APPLICATION_FAILURE_CODE or APPLICATION_REFUSED_CODE)
        """
        exitCode = APPLICATION_REFUSED_CODE

        if authorizedChecksum == "" or ApplicationTool.get_application_checksum(applicationDirectory) != authorizedChecksum:
            ApplicationTool.write_application_log(applicationDirectory, "start refused: the files of the application are not the authorized ones", "ERROR")
        elif ApplicationTool.find_application_process(applicationDirectory) != UNKNOWN_PROCESS_PID:
            ApplicationTool.write_application_log(applicationDirectory, "start refused: the application is already in progress", "WARNING")
        else:
            exitCode = APPLICATION_FAILURE_CODE
            applicationClass = ApplicationTool.load_application_class(applicationDirectory, Application)

            if applicationClass is not None:
                try:
                    exitCode = applicationClass.__init_from_directory__(applicationDirectory, readOnly=False).run()
                except Exception:
                    # the __init__ written by the user has an error
                    ApplicationTool.write_application_log(applicationDirectory, traceback.format_exc(), "ERROR")

        return exitCode

    @classmethod
    def __init_from_directory__(cls, applicationDirectory: str, readOnly: bool = True):
        """
            method used for initialize the class from the folder of an application: its sheet is read, its code is not executed
            (cls is the class which calls the method: a daughter gives its own type)

                return:
                    instance of the class which calls the method (ValueError if the application is not conform, see get_application_errors of the ApplicationTool)
        """
        sheet = ApplicationTool.read_application_sheet(applicationDirectory)

        if sheet == {}:
            raise ValueError("the folder does not contain a conform application")

        return cls(applicationDirectory=applicationDirectory,
                   applicationName=sheet["name"],
                   applicationVersion=sheet["version"],
                   applicationAuthor=sheet["author"],
                   applicationDescription=sheet["description"],
                   applicationStartFile=sheet["startFile"],
                   applicationStartsWithSenna=sheet["startsWithSenna"],
                   readOnly=readOnly)

    ###Properties###
    @property
    def applicationDirectory(self):
        return self._applicationDirectory

    @applicationDirectory.setter
    def applicationDirectory(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def applicationName(self):
        return self._applicationName

    @applicationName.setter
    def applicationName(self, value):
        if self.readOnly == False:
            if ApplicationTool.check_text_conformity(value):
                self._applicationName = value
                self.update_update_informations()
            else:
                raise TypeError("applicationName must be a short text on one line")
        else:
            raise PermissionError("readOnly class")

    @property
    def applicationVersion(self):
        return self._applicationVersion

    @applicationVersion.setter
    def applicationVersion(self, value):
        if self.readOnly == False:
            if ApplicationTool.check_text_conformity(value):
                self._applicationVersion = value
                self.update_update_informations()
            else:
                raise TypeError("applicationVersion must be a short text on one line")
        else:
            raise PermissionError("readOnly class")

    @property
    def applicationAuthor(self):
        return self._applicationAuthor

    @applicationAuthor.setter
    def applicationAuthor(self, value):
        if self.readOnly == False:
            if ApplicationTool.check_text_conformity(value):
                self._applicationAuthor = value
                self.update_update_informations()
            else:
                raise TypeError("applicationAuthor must be a short text on one line")
        else:
            raise PermissionError("readOnly class")

    @property
    def applicationDescription(self):
        return self._applicationDescription

    @applicationDescription.setter
    def applicationDescription(self, value):
        if self.readOnly == False:
            if ApplicationTool.check_text_conformity(value, MAX_APPLICATION_DESCRIPTION_LENGTH):
                self._applicationDescription = value
                self.update_update_informations()
            else:
                raise TypeError("applicationDescription must be a text on one line")
        else:
            raise PermissionError("readOnly class")

    @property
    def applicationStartFile(self):
        return self._applicationStartFile

    @applicationStartFile.setter
    def applicationStartFile(self, value):
        if self.readOnly == False:
            if ApplicationTool.check_start_file_conformity(value):
                self._applicationStartFile = value
                self.update_update_informations()
            else:
                raise TypeError("applicationStartFile must be a python file inside the folder of the application")
        else:
            raise PermissionError("readOnly class")

    @property
    def applicationStartsWithSenna(self):
        return self._applicationStartsWithSenna

    @applicationStartsWithSenna.setter
    def applicationStartsWithSenna(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._applicationStartsWithSenna = value
                self.update_update_informations()
            else:
                raise TypeError("applicationStartsWithSenna must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def applicationChecksum(self):
        return self._applicationChecksum

    @applicationChecksum.setter
    def applicationChecksum(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def applicationState(self):
        return self._applicationState

    @applicationState.setter
    def applicationState(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def applicationProcess(self):
        return self._applicationProcess

    @applicationProcess.setter
    def applicationProcess(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_applicationDirectory_conformity(self):
        """
            method used for check the applicationDirectory attribute conformity

                return:
                    bool
        """
        applicationDirectoryIsConform = False

        if self.check_attribute_type_conformity(self.applicationDirectory, str):
            applicationDirectoryIsConform = True

        return applicationDirectoryIsConform

    def check_applicationName_conformity(self):
        """
            method used for check the applicationName attribute conformity

                return:
                    bool
        """
        applicationNameIsConform = False

        if ApplicationTool.check_text_conformity(self.applicationName):
            applicationNameIsConform = True

        return applicationNameIsConform

    def check_applicationVersion_conformity(self):
        """
            method used for check the applicationVersion attribute conformity

                return:
                    bool
        """
        applicationVersionIsConform = False

        if ApplicationTool.check_text_conformity(self.applicationVersion):
            applicationVersionIsConform = True

        return applicationVersionIsConform

    def check_applicationAuthor_conformity(self):
        """
            method used for check the applicationAuthor attribute conformity

                return:
                    bool
        """
        applicationAuthorIsConform = False

        if ApplicationTool.check_text_conformity(self.applicationAuthor):
            applicationAuthorIsConform = True

        return applicationAuthorIsConform

    def check_applicationDescription_conformity(self):
        """
            method used for check the applicationDescription attribute conformity

                return:
                    bool
        """
        applicationDescriptionIsConform = False

        if ApplicationTool.check_text_conformity(self.applicationDescription, MAX_APPLICATION_DESCRIPTION_LENGTH):
            applicationDescriptionIsConform = True

        return applicationDescriptionIsConform

    def check_applicationStartFile_conformity(self):
        """
            method used for check the applicationStartFile attribute conformity

                return:
                    bool
        """
        applicationStartFileIsConform = False

        if ApplicationTool.check_start_file_conformity(self.applicationStartFile):
            applicationStartFileIsConform = True

        return applicationStartFileIsConform

    def check_applicationStartsWithSenna_conformity(self):
        """
            method used for check the applicationStartsWithSenna attribute conformity

                return:
                    bool
        """
        applicationStartsWithSennaIsConform = False

        if self.check_attribute_type_conformity(self.applicationStartsWithSenna, bool):
            applicationStartsWithSennaIsConform = True

        return applicationStartsWithSennaIsConform

    def check_applicationChecksum_conformity(self):
        """
            method used for check the applicationChecksum attribute conformity

                return:
                    bool
        """
        applicationChecksumIsConform = False

        if self.check_attribute_type_conformity(self.applicationChecksum, str):
            applicationChecksumIsConform = True

        return applicationChecksumIsConform

    def check_applicationState_conformity(self):
        """
            method used for check the applicationState attribute conformity

                return:
                    bool
        """
        applicationStateIsConform = False

        if self.applicationState in APPLICATION_STATES:
            applicationStateIsConform = True

        return applicationStateIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_applicationDirectory_conformity() and self.check_applicationName_conformity()
                    and self.check_applicationVersion_conformity() and self.check_applicationAuthor_conformity()
                    and self.check_applicationDescription_conformity() and self.check_applicationStartFile_conformity()
                    and self.check_applicationStartsWithSenna_conformity() and self.check_applicationChecksum_conformity()
                    and self.check_applicationState_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_application_directory(self, applicationDirectory: str):
        """
            method used by the class for set the folder of the application, and the program which goes with it

                return:
                    None
        """
        self._applicationDirectory = applicationDirectory
        self._applicationProcess = ApplicationProcess(processDirectory=applicationDirectory, readOnly=False)

    """methods written by the user in its daughter"""
    def on_start(self):
        """
            work of the application, written again by the user in its daughter
            (the application stays in progress after the end of the method, until senna asks to it to stop)

                return:
                    None
        """
        pass

    def on_stop(self):
        """
            last work of the application, written again by the user in its daughter: save a file, switch off a light...
            (always executed at the end of the application, even if on_start crashed, except if its program is killed)

                return:
                    None
        """
        pass

    def create_widget(self):
        """
            method written again by the user in its daughter if its application has a widget for the home page: a small container with a few elements
            (called before on_start; keep the elements in attributes, on_start can then change them: the home page follows by itself)

                return:
                    GraphicContainer (None: no widget)
        """
        return None

    """methods used in the code of the application"""
    def is_stop_asked(self):
        """
            method used for know if the application must stop

                return:
                    bool
        """
        if self._stopRequest.is_set() == False:
            if self._systemStopIsAsked or ApplicationTool.is_application_stop_asked(self.applicationDirectory):
                self._stopRequest.set()

        return self._stopRequest.is_set()

    def ask_stop(self):
        """
            method used by the application for stop itself, when its work is finished

                return:
                    None
        """
        self._stopRequest.set()

    def wait_stop(self, timeout: float = None):
        """
            method used for wait until senna asks to the application to stop: use it in on_start in place of time.sleep
            (timeout: maximum duration in seconds, None for wait without limit)

                return:
                    bool (True if the application must stop, False if the duration is finished)
        """
        # monotonic: this clock is not modified when the hour of the computer is corrected
        startTime = time.monotonic()
        mustStop = self.is_stop_asked()

        while mustStop == False and (timeout is None or time.monotonic() - startTime < timeout):
            pause = APPLICATION_STOP_CHECK_INTERVAL

            if timeout is not None:
                pause = min(pause, max(0, timeout - (time.monotonic() - startTime)))

            self._stopRequest.wait(pause)
            mustStop = self.is_stop_asked()

        return mustStop

    def write_log(self, message: str, level: str = BASIC_LOG_LEVEL):
        """
            method used for write a message in the log of the application: data/application.log

                return:
                    bool (False if the log can not be written)
        """
        return ApplicationTool.write_application_log(self.applicationDirectory, message, level)

    def get_data_path(self, fileName: str):
        """
            method used for get the path of a file in the data folder: the only folder where the application can write
            (a file written elsewhere in the folder of the application would remove its authorization)

                return:
                    str ("" if the application has no folder or if the name is not a text)
        """
        return ApplicationTool.get_application_file_path(self.applicationDirectory, fileName)

    def run(self):
        """
            method used by launch for execute the application until its end, in its own program: on_start, wait for the request to stop, on_stop
            (the errors of the user are written in the log of the application)

                return:
                    int (exit code of the program)
        """
        exitCode = APPLICATION_FAILURE_CODE

        # the programs started by the application will know who started them
        ProcessTool.set_senna_program_name(self.applicationName)
        ApplicationTool.write_running_file(self.applicationDirectory)
        self.listen_system_requests()
        self.write_log("application started")

        try:
            self.prepare_start()
            self.on_start()
            self.wait_stop()
        except SystemExit as request:
            # exit() in the code of the user: the application stops itself, a code different from 0 tells that it failed
            if request.code in (None, APPLICATION_SUCCESS_CODE):
                self.ask_stop()
            else:
                self.write_log("the application ended itself with an error code", "ERROR")
        except Exception:
            self.write_log(traceback.format_exc(), "ERROR")
        finally:
            try:
                self.on_stop()
            except Exception:
                self.write_log(traceback.format_exc(), "ERROR")

            self.stop_widget()

        # a stop asked is never a crash: the application must not be started again by a monitor
        if self.is_stop_asked():
            exitCode = APPLICATION_SUCCESS_CODE
            ApplicationTool.remove_running_file(self.applicationDirectory)
            self.write_log("application stopped")

        return exitCode

    def prepare_start(self):
        """
            method used by run for do the work of senna before on_start

                return:
                    None
        """
        self.start_widget()

    """notifications methods"""
    def send_notification(self, title: str, text: str = "", level: str = NOTIFICATION_LEVEL_INFORMATION, timeToLive: int = 0):
        """
            method used for show a message to the users, on the home page and in the browsers: the name of the application is written with it
                - level: see NOTIFICATION_LEVELS
                - timeToLive: duration in seconds after which the message is useless, 0 for keep it

                example:
                    self.send_notification("Téléchargement terminé", "Le film est prêt", NOTIFICATION_LEVEL_GOOD)

                return:
                    bool (False if a value is not conform or if it can not be saved)
        """
        manager = self.get_notification_manager()
        senderName = ""

        # imported here: most of the applications send nothing, they start faster
        from classes.notifications.notification import Notification

        if Notification.check_name_conformity(self.applicationName):
            senderName = self.applicationName

        return manager.notify(title, text, level, senderName, timeToLive)

    def create_notification_manager(self):
        """
            method used for choose where the notifications are kept: here, in the folder of the user, shared by all its programs

                return:
                    NotificationManager
        """
        from classes.notifications.notificationManager import NotificationManager

        return NotificationManager.create_computer_manager(os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, NOTIFICATIONS_FOLDER_NAME))

    def get_notification_manager(self):
        """
            method used for get the object which keeps the notifications, created the first time

                return:
                    NotificationManager
        """
        if self._notificationManager is None:
            self._notificationManager = self.create_notification_manager()

        return self._notificationManager

    """notes and timers methods"""
    def create_backup_manager(self):
        """
            method used for choose where the backups are kept: the folder shared by all the programs of the user

                return:
                    BackupManager
        """
        from classes.backups.backupManager import BackupManager

        return BackupManager.create_computer_manager(os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, BACKUPS_FOLDER_NAME))

    def get_backup_manager(self):
        """
            method used for get the object which keeps the backups of the choices of the users, created the first time

                return:
                    BackupManager
        """
        if self._backupManager is None:
            self._backupManager = self.create_backup_manager()

        return self._backupManager

    def create_child_mode_manager(self):
        """
            method used for choose where the limits of the children are kept: the folder shared by all the programs of the user

                return:
                    ChildModeManager
        """
        from classes.childModes.childModeManager import ChildModeManager

        return ChildModeManager.create_computer_manager(os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, CHILD_MODES_FOLDER_NAME))

    def get_child_mode_manager(self):
        """
            method used for get the object which keeps the limits of the children, created the first time

                return:
                    ChildModeManager
        """
        if self._childModeManager is None:
            self._childModeManager = self.create_child_mode_manager()

        return self._childModeManager

    def create_note_manager(self):
        """
            method used for choose where the notes are kept: the folder shared by all the programs of the user

                return:
                    NoteManager
        """
        from classes.notes.noteManager import NoteManager

        return NoteManager.create_computer_manager(os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, NOTES_FOLDER_NAME))

    def get_note_manager(self):
        """
            method used for get the object which keeps the notes of the inhabitants, created the first time

                return:
                    NoteManager
        """
        if self._noteManager is None:
            self._noteManager = self.create_note_manager()

        return self._noteManager

    def create_timer_manager(self):
        """
            method used for choose where the timers are kept: the folder shared by all the programs of the user

                return:
                    TimerManager
        """
        from classes.timers.timerManager import TimerManager

        return TimerManager.create_computer_manager(os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, TIMERS_FOLDER_NAME))

    def get_timer_manager(self):
        """
            method used for get the object which keeps the timers, created the first time

                return:
                    TimerManager
        """
        if self._timerManager is None:
            self._timerManager = self.create_timer_manager()

        return self._timerManager

    """widget methods"""
    def start_widget(self):
        """
            method used for give the widget of the application to the home page, if create_widget gives one

                return:
                    bool (False if the application has no widget)
        """
        success = False
        widget = self.create_widget()

        if widget is not None:
            # imported here: an application without widget does not need the graphic classes
            from classes.applications.widgets.widgetServer import WidgetServer
            from classes.tools.qtTools.qtTool import QtTool

            # an error of the changeMethod of an element is written in the log, the application continues
            QtTool.set_error_method(self.write_error)

            self._widgetServer = WidgetServer(applicationDirectory=self.applicationDirectory, readOnly=False)
            self._widgetServer.set_change_method(self.receive_widget_change)

            if self._widgetServer.set_widget(widget):
                success = self._widgetServer.start()
            else:
                self.write_log("create_widget must give a graphic container", "ERROR")

        return success

    def receive_widget_change(self, element, value):
        """
            method called when the user touches the widget on the home page: the element takes the value, then calls its changeMethod

                return:
                    None
        """
        element.receive_change(value)

    def write_error(self, error):
        """
            method called when a method used by an element raises an error: the application continues, the error is in the log

                return:
                    bool
        """
        return self.write_log("".join(traceback.format_exception(error)), "ERROR")

    def stop_widget(self):
        """
            method used for remove the widget from the home page, at the end of the application

                return:
                    None
        """
        if self._widgetServer is not None:
            self._widgetServer.stop()
            self._widgetServer = None

    """system methods"""
    def listen_system_requests(self):
        """
            method used by run for stop correctly when the computer asks it (example: Linux when it is switched off)

                return:
                    bool (False if the computer refuses: only the main thread of a program can receive these requests)
        """
        success = False

        def note_request(number, frame):
            # only a simple value is changed: the computer can interrupt python at any time, even in the middle of ask_stop
            self._systemStopIsAsked = True

        try:
            for request in (signal.SIGTERM, signal.SIGINT):
                signal.signal(request, note_request)
            success = True
        except ValueError:
            success = False

        return success

    """sheet methods"""
    def get_sheet(self):
        """
            method used for get the values of the sheet from the class

                return:
                    dict
        """
        return {
            "name": self.applicationName,
            "version": self.applicationVersion,
            "author": self.applicationAuthor,
            "description": self.applicationDescription,
            "startFile": self.applicationStartFile,
            "startsWithSenna": self.applicationStartsWithSenna
        }

    def save_sheet(self):
        """
            method used for write the values of the class in the sheet of the application
            (the content of the application changes: the user must authorize it again)

                return:
                    bool (False if the class is locked, if a value is not conform or if the file can not be written)
        """
        success = False

        if self.readOnly == False and ApplicationTool.write_application_sheet(self.applicationDirectory, self.get_sheet()):
            self._applicationChecksum = ApplicationTool.get_application_checksum(self.applicationDirectory)
            self.update_update_informations()
            success = True

        return success

    def reload(self):
        """
            method used for read again the sheet and the content of the application, when its files changed

                return:
                    bool (False if the class is locked or if the application is not conform anymore)
        """
        success = False

        if self.readOnly == False:
            sheet = ApplicationTool.read_application_sheet(self.applicationDirectory)

            if sheet != {}:
                self._applicationName = sheet["name"]
                self._applicationVersion = sheet["version"]
                self._applicationAuthor = sheet["author"]
                self._applicationDescription = sheet["description"]
                self._applicationStartFile = sheet["startFile"]
                self._applicationStartsWithSenna = sheet["startsWithSenna"]
                self._applicationChecksum = ApplicationTool.get_application_checksum(self.applicationDirectory)
                self.update_update_informations()
                success = True

        return success

    """authorization methods"""
    def is_authorized(self):
        """
            method used for know if the exact content of the application is authorized by the user

                return:
                    bool
        """
        return ApplicationTool.is_application_authorized(self.applicationDirectory)

    def authorize(self):
        """
            method used for keep the authorization of the user, call it only when the user accepted it
            (refused if a file changed since the class was created: the user must see the new content before, see reload)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            success = ApplicationTool.authorize_application(self.applicationDirectory, self.applicationChecksum)

        return success

    def revoke_authorization(self):
        """
            method used for remove the authorization: the application in progress continues, but it can not be started again, even by a monitor

                return:
                    bool (False if the class is locked or if the application was not authorized)
        """
        success = False

        if self.readOnly == False:
            success = ApplicationTool.revoke_application_authorization(self.applicationDirectory)

        return success

    """application manipulation methods"""
    def refresh(self):
        """
            method used for search again the state of the application on the computer

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            self.applicationProcess.refresh()
            self._applicationState = self.applicationProcess.get_application_state()
            self.update_update_informations()
            success = True

        return success

    def get_state(self):
        """
            method used for refresh and get the state of the application
            (a locked class gives its last known state)

                return:
                    str (one of APPLICATION_STATES)
        """
        self.refresh()

        return self.applicationState

    def start(self):
        """
            method used for start the application in its own program
            (an application which crashes just after its start gives True: get_state allows to know it)

                return:
                    bool (False if it is not authorized, if it is already in progress or if it can not be started)
        """
        success = False

        if self.refresh() and self.applicationState != APPLICATION_RUNNING:
            if self.is_watched():
                success = self._applicationMonitor.start_process(self._applicationMonitorName)
            else:
                success = self.applicationProcess.start()

            self.refresh()

        return success

    def stop(self, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for ask to the application to stop: it executes on_stop, then its program ends
                - forceStop: True for kill the program if it does not stop by itself
                - a monitor which watches the application does not start it again

                return:
                    bool (True if the application is ended by the method)
        """
        success = False

        if self.refresh():
            if self.is_watched():
                success = self._applicationMonitor.stop_process(self._applicationMonitorName, timeout, forceStop)
            else:
                success = self.applicationProcess.stop(timeout, forceStop)

            self.refresh()

        return success

    def restart(self, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for stop the application and start it again: it is not stopped if it is not authorized
            (an application which is not in progress is only started)

                return:
                    bool (True if the application is started again)
        """
        success = False

        if self.refresh():
            if self.is_watched():
                success = self._applicationMonitor.restart_process(self._applicationMonitorName, timeout, forceStop)
            else:
                success = self.applicationProcess.restart(timeout, forceStop)

            self.refresh()

        return success

    """monitor methods"""
    def watch(self, monitor):
        """
            method used for give the application to a ProcessMonitor: it starts it, and starts it again if it crashes
            (the application is known in the monitor by its applicationName)

                return:
                    bool (False if the application is not authorized, if it is already watched or if the monitor refuses it)
        """
        # imported here and not at the beginning of the file: an application which does not use a monitor starts faster
        from classes.monitors.processMonitor import ProcessMonitor

        success = False

        if self.readOnly == False and self.is_watched() == False and self.check_attribute_type_conformity(monitor, ProcessMonitor):
            if self.is_authorized() and monitor.add_process(self.applicationName, self.applicationProcess):
                self._applicationMonitor = monitor
                self._applicationMonitorName = self.applicationName
                success = True

        return success

    def unwatch(self):
        """
            method used for stop watching the application: it is not stopped, it continues

                return:
                    bool (False if the class is locked, if the application is not watched or if the monitor refuses)
        """
        success = False

        if self.readOnly == False and self.is_watched():
            if self._applicationMonitor.remove_process(self._applicationMonitorName):
                self._applicationMonitor = None
                self._applicationMonitorName = ""
                success = True

        return success

    def is_watched(self):
        """
            method used for know if a monitor watches the application
            (the application can also be removed directly from the monitor)

                return:
                    bool
        """
        isWatched = False

        if self._applicationMonitor is not None:
            isWatched = self._applicationMonitor.get_process(self._applicationMonitorName) is self.applicationProcess

        return isWatched

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the saved informations of the class, called by __init_from_dict__ after its creation
            (the files of the application are not read: refresh and reload search the current informations)

                return:
                    bool
        """
        for key in ("applicationDirectory", "applicationChecksum"):
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

        if data["applicationState"] not in APPLICATION_STATES:
            raise ValueError("applicationState must be one of APPLICATION_STATES")

        # the program of another folder is another program
        if data["applicationDirectory"] != self.applicationDirectory:
            self.set_application_directory(data["applicationDirectory"])

        self._applicationChecksum = data["applicationChecksum"]
        self._applicationState = data["applicationState"]

        return True

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in ["applicationName", "applicationVersion", "applicationAuthor", "applicationDescription", "applicationStartFile", "applicationStartsWithSenna"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the program and the monitor are not given: they only exist in the current program)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'applicationDirectory': self.applicationDirectory,
                    'applicationName': self.applicationName,
                    'applicationVersion': self.applicationVersion,
                    'applicationAuthor': self.applicationAuthor,
                    'applicationDescription': self.applicationDescription,
                    'applicationStartFile': self.applicationStartFile,
                    'applicationStartsWithSenna': self.applicationStartsWithSenna,
                    'applicationChecksum': self.applicationChecksum,
                    'applicationState': self.applicationState
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.applicationName = data['applicationName']
                    self.applicationVersion = data['applicationVersion']
                    self.applicationAuthor = data['applicationAuthor']
                    self.applicationDescription = data['applicationDescription']
                    self.applicationStartFile = data['applicationStartFile']
                    self.applicationStartsWithSenna = data['applicationStartsWithSenna']
                    self.restore_informations(data)

                    if MainClass.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                applicationDirectory: {self.applicationDirectory}\n\
                applicationName: {self.applicationName}\n\
                applicationVersion: {self.applicationVersion}\n\
                applicationAuthor: {self.applicationAuthor}\n\
                applicationDescription: {self.applicationDescription}\n\
                applicationStartFile: {self.applicationStartFile}\n\
                applicationStartsWithSenna: {self.applicationStartsWithSenna}\n\
                applicationChecksum: {self.applicationChecksum}\n\
                applicationState: {self.applicationState}\n")
        else:
            return NOT_CONFORM_TEXT
