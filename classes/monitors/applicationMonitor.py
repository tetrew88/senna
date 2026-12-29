"""core imports"""
from globalValues import APPLICATION_RUNNING
from globalValues import APPLICATION_SHEET_FILE_NAME
from globalValues import APPLICATION_STOPPED
from classes.monitors.processMonitor import *
from classes.applications.application import Application
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.fileTools.fileTool import FileTool
from classes.events.applicationEvents.applicationEvent import ApplicationEvent
from classes.events.applicationEvents.applicationOperationEvents.applicationAuthorizationRevoked import ApplicationAuthorizationRevoked
from classes.events.applicationEvents.applicationOperationEvents.applicationAuthorized import ApplicationAuthorized
from classes.events.applicationEvents.applicationOperationEvents.applicationCrashed import ApplicationCrashed
from classes.events.applicationEvents.applicationOperationEvents.applicationDiscovered import ApplicationDiscovered
from classes.events.applicationEvents.applicationOperationEvents.applicationFilesChanged import ApplicationFilesChanged
from classes.events.applicationEvents.applicationOperationEvents.applicationRemoved import ApplicationRemoved
from classes.events.applicationEvents.applicationOperationEvents.applicationRestarted import ApplicationRestarted
from classes.events.applicationEvents.applicationOperationEvents.applicationStarted import ApplicationStarted
from classes.events.applicationEvents.applicationOperationEvents.applicationStopped import ApplicationStopped
from classes.events.applicationEvents.applicationStorageEvents.applicationRegistered import ApplicationRegistered
from classes.events.applicationEvents.applicationStorageEvents.applicationUnregistered import ApplicationUnregistered
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationNotAuthorized import ApplicationNotAuthorized
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationNotFound import ApplicationNotFound
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationRestartLimitReached import ApplicationRestartLimitReached
from classes.events.errors.applicationErrors.applicationOperationErrors.failedAuthorizeApplication import FailedAuthorizeApplication
from classes.events.errors.applicationErrors.applicationOperationErrors.failedRestartApplication import FailedRestartApplication
from classes.events.errors.applicationErrors.applicationOperationErrors.failedStartApplication import FailedStartApplication
from classes.events.errors.applicationErrors.applicationOperationErrors.failedStopApplication import FailedStopApplication
from classes.events.errors.applicationErrors.applicationStorageErrors.failedRegisterApplication import FailedRegisterApplication

"""basic values"""
BASIC_DESCRIPTION = "instance of application monitor"
BASIC_CLASS_DESCRIPTION = "class which finds the applications of a folder, starts those which start with senna and starts again those which crash"

class ApplicationMonitor(ProcessMonitor):
    """
        class which finds the applications of a folder, starts those which start with senna and starts again those which crash
            heritage:
                MainClass
                Monitor
                ProcessMonitor

            example:
                class MyMonitor(ApplicationMonitor):
                    def on_event(self, event):
                        if isinstance(event, (ApplicationDiscovered, ApplicationFilesChanged)):
                            # show the application to the user, and keep the applicationChecksum shown with it
                            print(event.targetApplicationName, "waits for your authorization")

                monitor = MyMonitor(monitorName="applications", applicationsDirectory="applications", logFilePath="logs/applications.log", readOnly=False)
                monitor.start()

                # only if the user accepts: the application is started at the next check if it starts with senna
                monitor.authorize_application("weather", checksumShownToTheUser)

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

                monitorName: str
                monitorInterval: int or float (in seconds)
                logFilePath: str

                applicationsDirectory: str

                maxProcessRestarts: int
                processRestartPeriod: int or float (in seconds)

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

                monitor informations:
                    monitorName: name of the monitor, written in its log (str)
                    monitorInterval: duration between two checks, in seconds (float)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)

                application monitor informations:
                    applicationsDirectory: folder which contains the folders of the applications, "" for search nothing (str)

                process monitor informations:
                    maxProcessRestarts: number of restarts accepted during the period, the program is given up after (int (0: never start again))
                    processRestartPeriod: duration of the period, in seconds (float)

                monitor work informations (never saved: a monitor loaded from a dict is not started and knows no application):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorProcessCount: number of watched applications, a known application is watched when it is started (int) (readonly)
                    monitorRunningProcessCount: number of watched applications in progress at the last check (int) (readonly)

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

            work done at each check:
                1. the applications of applicationsDirectory are searched: a new one, or one whose files changed, is signaled
                2. the authorized applications with applicationStartsWithSenna are started, only one time: an application stopped by the user stays stopped
                3. the applications which crashed are started again, until maxProcessRestarts (see ProcessMonitor)

            rules:
                - an application which is not authorized is never started: its files are read again just before each start
                - an application in progress continues when its files change, when the monitor stops or when senna ends
                - a changed application is started again only after a new authorization, and with restart_application if it is still in progress
                - an application given up is started again when the user authorizes its corrected files
                - two applications can not have the same name: the second one is refused

            events of an application (the events of the ProcessMonitor are replaced by those of the applications):
                ApplicationDiscovered: new application, never authorized (again if its files change before the authorization)
                ApplicationFilesChanged: the files are not the authorized ones anymore, the user must authorize the application again (again at each new content)
                ApplicationAuthorized, ApplicationAuthorizationRevoked: the user changed the authorization, with the monitor or with another program
                ApplicationRemoved: the folder of the application does not exist anymore
                ApplicationRegistered, ApplicationUnregistered: the monitor begins, or ends, to watch the program of the application
                ApplicationStarted, ApplicationStopped, ApplicationCrashed, ApplicationRestarted: life of the program
                ApplicationRestartLimitReached: it crashed too many times, it is given up
                ApplicationNotAuthorized, ApplicationNotFound, FailedStartApplication, FailedStopApplication...: a request failed

            (the state of a watched application is given by get_process_state, see ProcessMonitor)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ApplicationMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ApplicationMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ApplicationMonitor)

                check methods:
                    check_applicationsDirectory_conformity: method used for check the conformity of the applicationsDirectory attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                get methods:
                    get_application_names: method used for get the names of the known applications (return: list of str)
                    get_application: method used for get a known application (return: Application (None if the name is unknown))
                    get_unauthorized_applications: method used for get the applications to show to the user (return: list of str (their names))

                applications methods:
                    find_applications: method used for find the new applications of applicationsDirectory, and forget the removed ones (return: list of str (names of the new applications))
                    add_application: method used for add an application to the monitor, it can be in another folder (return: bool)
                    forget_application: method used by the monitor for forget an application, it continues if it is in progress (return: None)

                authorization methods:
                    authorize_application: method used for keep the authorization of the user, call it only when the user accepted it (return: bool)
                    revoke_application_authorization: method used for remove the authorization of an application (return: bool)

                application manipulation methods:
                    start_application: method used for start an application and watch it (return: bool)
                    stop_application: method used for stop an application without starting it again (return: bool)
                    restart_application: method used for stop an application and start it again, with its new files if they are authorized (return: bool)
                    prepare_application: method used by start_application and restart_application for check the authorization of an application and watch it (return: bool (False if it can not be started))

                process manipulation methods:
                    remove_process: method used for stop watching a program, the program continues (return: bool)

                application check methods:
                    execute_check: work of the monitor, called at each check (return: bool (True if all is good))
                    check_applications: method used for find and check all the applications (return: bool (True if all is good))
                    check_application: method used for check the files and the authorization of an application, and start it if it is needed (return: bool (True if it is authorized))
                    read_application_files: method used for read again an application if its files changed (return: None)
                    check_application_authorization: method used for signal a change of the authorization (return: bool (True if the application is authorized))
                    set_automatic_start: method used for choose if the monitor starts by itself the applications which start with senna (return: bool (False if the monitor is locked or if the value is not a bool))
                    ask_authorized_application: method used when the user authorizes an application for ask its start, if it is needed (return: None)
                    launch_asked_application: method used for prepare the start of an application, done by check_processes (return: bool (True if the application will be started))

                process check methods:
                    handle_ended_process: method used when a watched program is ended for know if it crashed (return: bool (True if it ended normally))
                    launch_process: method used for start a program for the first time, or after a crash, if it is authorized (return: bool)

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict)
                    get_application_event_classes: method used for get the event of an application which replaces the event of its program (return: dict)
                    get_event_text: method used for get the text of an event written in the log (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)
                    emit_process_event: method used for create an event about a watched program, or about its application, and emit it (return: bool)
                    emit_application_event: method used for create an event about an application and emit it (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # False: the applications are only started by start_application, see set_automatic_start
    _startsApplications = True

    def __init__(self, applicationsDirectory: str = "", maxProcessRestarts: int = MAX_PROCESS_RESTARTS, processRestartPeriod: float = PROCESS_RESTART_PERIOD, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ApplicationMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ApplicationMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ProcessMonitor.__init__(self,
                                    maxProcessRestarts=maxProcessRestarts,
                                    processRestartPeriod=processRestartPeriod,
                                    monitorName=monitorName,
                                    monitorInterval=monitorInterval,
                                    logFilePath=logFilePath,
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

            if self.check_attribute_type_conformity(applicationsDirectory, str):
                self._applicationsDirectory = applicationsDirectory

                # known applications, never saved: {name of the application: its record, see add_application}
                self._applications = {}

                # folders which can not be used, not read again before a change: {name of the folder: state of its files}
                self._refusedDirectories = {}
            else:
                raise TypeError("applicationsDirectory must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def applicationsDirectory(self):
        return self._applicationsDirectory

    @applicationsDirectory.setter
    def applicationsDirectory(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._applicationsDirectory = value
                self.update_update_informations()
            else:
                raise TypeError("applicationsDirectory must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_applicationsDirectory_conformity(self):
        """
            method used for check the applicationsDirectory attribute conformity

                return:
                    bool
        """
        applicationsDirectoryIsConform = False

        if self.check_attribute_type_conformity(self.applicationsDirectory, str):
            applicationsDirectoryIsConform = True

        return applicationsDirectoryIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ProcessMonitor.check_attributes_conformity(self):
            if self.check_applicationsDirectory_conformity():
                attributesAreConform = True

        return attributesAreConform

    """get methods"""
    def get_application_names(self):
        """
            method used for get the names of the known applications, watched or not

                return:
                    list of str
        """
        return list(self._applications.keys())

    def get_application(self, name: str):
        """
            method used for get a known application
            (use start_application and stop_application of the monitor for start it and stop it: the monitor must know what the user wants)

                return:
                    Application (None if the name is unknown)
        """
        application = None

        if self.check_attribute_type_conformity(name, str):
            # get: the monitor can forget the application at the same time
            record = self._applications.get(name)

            if record is not None:
                application = record["application"]

        return application

    def get_unauthorized_applications(self):
        """
            method used for get the applications to show to the user: at the last check they were not authorized, or a file changed

                return:
                    list of str (names of the applications)
        """
        # copy: the monitor can add an application at the same time
        applications = self._applications.copy()

        return [name for name in applications if applications[name]["isAuthorized"] == False]

    """applications methods"""
    def find_applications(self):
        """
            method used for find the new applications of applicationsDirectory, and forget those whose folder does not exist anymore
            (nothing of their code is executed)

                return:
                    list of str (names of the new applications)
        """
        newNames = []

        if self.readOnly == False:
            with self._monitorLock:
                for name in self.get_application_names():
                    application = self.get_application(name)

                    # None: on_event can forget an application during the search
                    if application is not None and FileTool.file_exists(ApplicationTool.join_path(application.applicationDirectory, APPLICATION_SHEET_FILE_NAME)) == False:
                        self.forget_application(name)
                        self.emit_application_event(ApplicationRemoved, application)

                knownDirectories = [ApplicationTool.get_authorization_name(record["application"].applicationDirectory) for record in self._applications.values()]

                for directory in ApplicationTool.find_sheet_directories(self.applicationsDirectory):
                    directoryName = ApplicationTool.get_authorization_name(directory)

                    if directoryName not in knownDirectories:
                        filesState = ApplicationTool.get_application_files_state(directory)

                        # a refused folder is read again only if its files changed
                        if self._refusedDirectories.get(directoryName) != filesState:
                            try:
                                application = Application.__init_from_directory__(directory, readOnly=False)
                            except Exception:
                                # the sheet is not conform, or the user is still writing it
                                application = None

                            if self.add_application(application):
                                self._refusedDirectories.pop(directoryName, None)
                                newNames.append(application.applicationName)
                            else:
                                self._refusedDirectories[directoryName] = filesState

        return newNames

    def add_application(self, application: Application):
        """
            method used for add an application to the monitor, it can be in another folder than applicationsDirectory
            (two applications can not have the same name: the second one is refused, and the refusal is an event)

                return:
                    bool (False if the monitor is locked, if the application is locked, or if its name is empty or already used)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(application, Application):
            if application.readOnly == False and application.applicationName != "" and application.applicationDirectory != "":
                with self._monitorLock:
                    name = application.applicationName

                    if name not in self._applications and name not in self.get_process_names():
                        self._applications[name] = {
                            "application": application,

                            # None: never read, the next check reads the files
                            "filesState": None,
                            "applicationChecksum": "",

                            # None: never checked
                            "isAuthorized": None,

                            # content of the last event which waits for the user, None: no event
                            "signaledChecksum": None,

                            # request to start, done as soon as the application is authorized
                            # (an application already in progress is not started a second time, but it must be watched)
                            "startIsAsked": self._startsApplications and (application.applicationStartsWithSenna or application.get_state() == APPLICATION_RUNNING)
                        }
                        success = True

                    elif self.get_application(name) is not application:
                        self.emit_application_event(FailedRegisterApplication, application, "another application has the same name", storageName=self.monitorName)

        return success

    def forget_application(self, name: str):
        """
            method used by the monitor for forget an application: it is not stopped, it continues

                return:
                    None
        """
        # before the end of the record: the event of remove_process is about the application
        self.remove_process(name)
        self._applications.pop(name, None)

        # the name is free: a folder refused because of it can be accepted now
        self._refusedDirectories.clear()

    """authorization methods"""
    def authorize_application(self, name: str, applicationChecksum: str):
        """
            method used for keep the authorization of the user, call it only when the user accepted it
                - applicationChecksum: applicationChecksum of the application when it was shown to the user
                  (the monitor reads again the changed files: the user must never authorize files that he did not see)

            (if it starts with senna, the application is started at the next check)

                return:
                    bool (False if the monitor is locked, if the application is unknown or if its files are not those shown to the user)
        """
        success = False

        if self.readOnly == False:
            with self._monitorLock:
                application = self.get_application(name)

                if application is None:
                    self.emit_application_event(ApplicationNotFound, None)
                elif application.applicationChecksum == applicationChecksum and application.authorize():
                    self.read_application_files(name)
                    self.check_application_authorization(name)
                    success = True
                else:
                    self.emit_application_event(FailedAuthorizeApplication, application)

        return success

    def revoke_application_authorization(self, name: str):
        """
            method used for remove the authorization of an application: if it is in progress it continues, but it can not be started again

                return:
                    bool (False if the monitor is locked, if the application is unknown or if it was not authorized)
        """
        success = False

        if self.readOnly == False:
            with self._monitorLock:
                application = self.get_application(name)

                if application is None:
                    self.emit_application_event(ApplicationNotFound, None)
                elif application.revoke_authorization():
                    self.check_application_authorization(name)
                    success = True

        return success

    """application manipulation methods"""
    def start_application(self, name: str):
        """
            method used for start an application and watch it: it is started again if it crashes
            (if it is not authorized, it will be started as soon as the user authorizes it)

                return:
                    bool (False if the application is unknown, not authorized, already in progress or if it can not be started)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and self.prepare_application(name):
                success = self.start_process(name)

        return success

    def stop_application(self, name: str, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for ask to an application to stop: the monitor does not start it again
            (forceStop: True for kill the program if it does not stop by itself)

                return:
                    bool (True if the application is ended)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False:
                application = self.get_application(name)

                if application is None:
                    self.emit_application_event(ApplicationNotFound, None)
                else:
                    self._applications[name]["startIsAsked"] = False

                    if self.get_process(name) is application.applicationProcess:
                        success = self.stop_process(name, timeout, forceStop)
                    elif application.stop(timeout, forceStop):
                        # it was in progress without being watched: its files changed before the start of the monitor
                        self.emit_application_event(ApplicationStopped, application)
                        success = True
                    else:
                        self.emit_application_event(FailedStopApplication, application)

        return success

    def restart_application(self, name: str, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for stop an application and start it again: it is not stopped if its files are not authorized
            (forceStop: True for kill the program if it does not stop by itself)

                return:
                    bool (True if the application is started again)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and self.prepare_application(name):
                success = self.restart_process(name, timeout, forceStop)

        return success

    def prepare_application(self, name: str):
        """
            method used by start_application and restart_application for check the authorization of an application and watch it

                return:
                    bool (False if the application can not be started: an event tells why)
        """
        isReady = False
        application = self.get_application(name)

        if application is None:
            self.emit_application_event(ApplicationNotFound, None)
        elif application.is_authorized() == False:
            self._applications[name]["startIsAsked"] = True
            self.emit_application_event(ApplicationNotAuthorized, application)
        else:
            self._applications[name]["startIsAsked"] = False

            if self.get_process(name) is application.applicationProcess or application.watch(self):
                isReady = True
            else:
                self.emit_application_event(FailedStartApplication, application, "the monitor can not watch the application")

        return isReady

    """process manipulation methods"""
    def remove_process(self, name: str):
        """
            method used for stop watching a program: the program is not stopped, it continues
            (an application stays known by the monitor: start_application watches it again)

                return:
                    bool (False if the name is unknown or if the monitor is locked)
        """
        with self._monitorLock:
            if self.readOnly == False and name in self.get_application_names():
                self._applications[name]["startIsAsked"] = False

            return ProcessMonitor.remove_process(self, name)

    """application check methods"""
    def execute_check(self):
        """
            work of the monitor, called at each check: the applications first, then their programs

                return:
                    bool (True if all is good)
        """
        applicationsAreGood = self.check_applications()

        return self.check_processes() and applicationsAreGood

    def check_applications(self):
        """
            method used for find and check all the applications
            (an error on an application does not prevent the check of the others)

                return:
                    bool (False if an application waits for the authorization of the user)
        """
        success = True

        with self._monitorLock:
            self.find_applications()

            for name in self.get_application_names():
                try:
                    # on_event can forget an application during the check
                    if name in self.get_application_names() and self.check_application(name) == False:
                        success = False
                except Exception as error:
                    # the text of the error can contain a secret: only its name is given
                    self.emit_monitor_event("failedCheck", f"{name}: {type(error).__name__}")
                    success = False

        return success

    def check_application(self, name: str):
        """
            method used for check the files and the authorization of an application, and prepare its start if it is asked

                return:
                    bool (True if the application is authorized, False if it is not or if the name is unknown)
        """
        isAuthorized = False

        with self._monitorLock:
            if self.get_application(name) is not None:
                self.read_application_files(name)
                application = self._applications[name]["application"]

                # the name written in the sheet changed: it is another application for the monitor
                if application.applicationName != name and self.readOnly == False:
                    self.forget_application(name)
                    name = application.applicationName

                    if self.add_application(application):
                        self.read_application_files(name)
                    else:
                        # refused, and already signaled: not read again before another change
                        directoryName = ApplicationTool.get_authorization_name(application.applicationDirectory)
                        self._refusedDirectories[directoryName] = ApplicationTool.get_application_files_state(application.applicationDirectory)

                # the new name can be the one of another application
                if self.get_application(name) is application:
                    isAuthorized = self.check_application_authorization(name)

                    # on_event can forget the application
                    if isAuthorized and self.get_application(name) is application:
                        self.launch_asked_application(name)

        return isAuthorized

    def read_application_files(self, name: str):
        """
            method used for read again an application if its files changed since the last check
            (the content of the files is read only if a name, a size or a date changed)

                return:
                    None
        """
        record = self._applications[name]
        application = record["application"]
        filesState = ApplicationTool.get_application_files_state(application.applicationDirectory)

        if filesState != record["filesState"]:
            record["filesState"] = filesState

            # the user must see the new sheet before authorizing it
            if self.readOnly == False and application.reload():
                record["applicationChecksum"] = application.applicationChecksum
            else:
                record["applicationChecksum"] = ApplicationTool.get_application_checksum(application.applicationDirectory)

    def check_application_authorization(self, name: str):
        """
            method used for know if the files of an application are the authorized ones, and signal a change with one event
            (a file can be read while it is written: the application is signaled again if its content changes after the event, the authorization of the first content is refused)

                return:
                    bool (True if the application is authorized)
        """
        record = self._applications[name]
        application = record["application"]
        wasAuthorized = record["isAuthorized"]
        authorizedChecksum = ApplicationTool.get_authorized_checksum(application.applicationDirectory)
        isAuthorized = authorizedChecksum != "" and authorizedChecksum == record["applicationChecksum"]

        # before the events: on_event can authorize immediately the application
        record["isAuthorized"] = isAuthorized

        # None: the user did not receive an event about this application
        contentIsNew = record["signaledChecksum"] is not None and record["signaledChecksum"] != record["applicationChecksum"]

        if isAuthorized:
            record["signaledChecksum"] = None

            if wasAuthorized == False:
                self.ask_authorized_application(name)
                self.emit_application_event(ApplicationAuthorized, application)

        # the same content is signaled only one time
        elif wasAuthorized != False or contentIsNew:
            if authorizedChecksum != "":
                record["signaledChecksum"] = record["applicationChecksum"]
                self.emit_application_event(ApplicationFilesChanged, application)
            elif wasAuthorized:
                self.emit_application_event(ApplicationAuthorizationRevoked, application)
            else:
                record["signaledChecksum"] = record["applicationChecksum"]
                self.emit_application_event(ApplicationDiscovered, application)

        # on_event can change the authorization
        return record["isAuthorized"]

    def set_automatic_start(self, isAutomatic: bool):
        """
            method used for choose if the monitor starts by itself the applications which start with senna, and watches those already in progress, True at the beginning
            (False for a second monitor of the same folder: two monitors would start each application two times. It only watches the applications that it starts)

                return:
                    bool (False if the monitor is locked or if the value is not a bool)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(isAutomatic, bool):
            self._startsApplications = isAutomatic
            success = True

        return success

    def ask_authorized_application(self, name: str):
        """
            method used when the user authorizes an application for ask its start
                - it starts with senna, and it was never started by the monitor
                - or it was given up because of its crashes: the user corrected its files

                return:
                    None
        """
        application = self.get_application(name)
        isWatched = self.get_process(name) is application.applicationProcess

        if (self._startsApplications and application.applicationStartsWithSenna and isWatched == False) or self.get_process_state(name) == PROCESS_ABANDONED:
            self._applications[name]["startIsAsked"] = True

    def launch_asked_application(self, name: str):
        """
            method used for prepare the start of an authorized application, if it is asked: check_processes starts it just after
            (an application already in progress is only watched)

                return:
                    bool (True if the application will be started or watched)
        """
        isReady = False
        record = self._applications[name]
        application = record["application"]

        if record["startIsAsked"] and self.readOnly == False:
            record["startIsAsked"] = False

            if self.get_process(name) is application.applicationProcess:
                # stopped because its files changed, or given up
                if self.get_process_state(name) != PROCESS_RUNNING:
                    self._watchedProcesses[name]["state"] = PROCESS_WAITING
                    self._watchedProcesses[name]["restartTimes"] = []

                isReady = True
            elif application.watch(self):
                isReady = True
            else:
                self.emit_application_event(FailedStartApplication, application, "the monitor can not watch the application")

        return isReady

    """process check methods"""
    def handle_ended_process(self, name: str):
        """
            method used when a watched program is ended, for know if it crashed
            (an application writes if its end is normal: it is known even if it was started by a previous monitor)

                return:
                    bool (True if the program ended normally)
        """
        success = False
        process = self.get_process(name)
        application = self.get_application(name)

        if application is not None and application.applicationProcess is process and process.get_application_state() == APPLICATION_STOPPED:
            self._watchedProcesses[name]["state"] = PROCESS_STOPPED
            self.emit_process_event(ProcessStopped, name, process)
            success = True
        else:
            success = ProcessMonitor.handle_ended_process(self, name)

        return success

    def launch_process(self, name: str):
        """
            method used for start a watched program which is not in progress: for the first time, or after a crash
            (an application whose files changed is not started: it waits for the authorization, without losing its restarts)

                return:
                    bool (True if the program is in progress)
        """
        success = False
        application = self.get_application(name)

        if application is not None and application.applicationProcess is self.get_process(name) and application.is_authorized() == False:
            self._watchedProcesses[name]["state"] = PROCESS_STOPPED
            self._applications[name]["startIsAsked"] = True
            self.emit_application_event(ApplicationNotAuthorized, application)
        else:
            success = ProcessMonitor.launch_process(self, name)

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class ApplicationMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorStarted import ApplicationMonitorStarted
        from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorStopped import ApplicationMonitorStopped
        from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedStartApplicationMonitor import FailedStartApplicationMonitor
        from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedStopApplicationMonitor import FailedStopApplicationMonitor
        from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedCheckApplications import FailedCheckApplications

        return {
            "started": ApplicationMonitorStarted,
            "stopped": ApplicationMonitorStopped,
            "failedStart": FailedStartApplicationMonitor,
            "failedStop": FailedStopApplicationMonitor,
            "failedCheck": FailedCheckApplications
        }

    def get_application_event_classes(self):
        """
            method used for get the event of an application which replaces the event of its program

                return:
                    dict ({class of the event of the program: class of the event of the application})
        """
        return {
            ProcessRegistered: ApplicationRegistered,
            ProcessUnregistered: ApplicationUnregistered,
            ProcessStarted: ApplicationStarted,
            ProcessStopped: ApplicationStopped,
            ProcessRestarted: ApplicationRestarted,
            ProcessCrashed: ApplicationCrashed,
            ProcessRestartLimitReached: ApplicationRestartLimitReached,
            FailedStartProcess: FailedStartApplication,
            FailedStopProcess: FailedStopApplication,
            FailedRestartProcess: FailedRestartApplication
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the application and its exit code

                return:
                    str
        """
        if self.check_attribute_type_conformity(event, ApplicationEvent):
            text = event.event

            if event.targetApplicationName != "":
                text = f"{text}: {event.targetApplicationName}"

            if event.subEvent != "":
                text = f"{text} ({event.subEvent})"

            # 0 means that the code is unknown
            if self.check_attribute_type_conformity(event, ApplicationCrashed) and event.exitCode != 0:
                text = f"{text} (exit code {event.exitCode})"
        else:
            text = ProcessMonitor.get_event_text(self, event)

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = ProcessMonitor.get_event_log_level(self, event)

        if self.check_attribute_type_conformity(event, (ApplicationCrashed, ApplicationFilesChanged)):
            level = "WARNING"

        return level

    def emit_process_event(self, eventClass, name: str, process: Process, **attributes):
        """
            method used for create an event about a watched program and emit it
            (if the program executes an application, the event is about the application, see get_application_event_classes)

                return:
                    bool
        """
        success = False
        application = self.get_application(name)
        applicationEventClasses = self.get_application_event_classes()

        if application is not None and application.applicationProcess is process and eventClass in applicationEventClasses:
            # the number of the old program is not in the events of the applications
            attributes.pop("oldProcessPid", None)

            success = self.emit_application_event(applicationEventClasses[eventClass], application, **attributes)
        else:
            success = ProcessMonitor.emit_process_event(self, eventClass, name, process, **attributes)

        return success

    def emit_application_event(self, eventClass, application: Application, subEvent: str = "", **attributes):
        """
            method used for create an event about an application and emit it
                - application: None if the application is unknown
                - **attributes: other attributes of the event, example: exitCode=3

                return:
                    bool
        """
        event = eventClass(subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **attributes)

        if application is not None:
            # the event contains the current state of the application
            application.refresh()
            event.set_target_from_application(application)

        return self.emit_event(event)

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new values are used from the next check, without stopping the monitor)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                if "applicationsDirectory" in updateData.keys():
                    self.applicationsDirectory = updateData["applicationsDirectory"]
                    success = True

                # the mother updates its own attributes
                if ProcessMonitor.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the applications are not given: the first check finds them again)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = ProcessMonitor.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'applicationsDirectory': self.applicationsDirectory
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
                    self.applicationsDirectory = data['applicationsDirectory']

                    if ProcessMonitor.from_dict(self, data):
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
            return (f"{ProcessMonitor.__str__(self)}\
                applicationsDirectory: {self.applicationsDirectory}\n")
        else:
            return NOT_CONFORM_TEXT
