"""core imports"""
from globalValues import APPLICATION_CRASHED
from globalValues import APPLICATION_RUNNING
from globalValues import APPLICATION_STOPPED
from classes.utils.processes.sennaProcess import *
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.processTools.processTool import ProcessTool

"""basic values"""
BASIC_DESCRIPTION = "instance of application process"
BASIC_CLASS_DESCRIPTION = "class contained all informations of the program which executes an application, searched with the ProcessTool"

class ApplicationProcess(SennaProcess):
    """
        class contained all informations of the program which executes an application, searched with the ProcessTool:

            (created by the class Application, a ProcessMonitor can watch it like any other process)

            differences with SennaProcess:
                start and restart: refused if the exact content of the application is not authorized by the user, even when a monitor asks it
                stop: the application is asked to stop with a file, it works on all the systems, and its on_stop method is executed
                refresh: the program is found again if it was started before the last start of senna

            heritage:
                MainClass
                Process
                SennaProcess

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

                processPid: int
                processCommand: list (created by start)
                processDirectory: str (folder of the application)
                includeProcessorUsage: bool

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

                process informations: see Process
                senna process informations: see SennaProcess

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
                __init__: init of the class, search the informations of the program on the computer

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the computer, written in MainClass (return: ApplicationProcess)
                    __init_from_json__: method used for initialize the class from json value, without search on the computer, written in MainClass (return: ApplicationProcess)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the computer, written in MainClass (return: ApplicationProcess)

                get methods:
                    get_application_state: method used for get the state of the application at the last refresh (return: str (one of APPLICATION_STATES))

                refresh methods:
                    refresh: method used for search again the informations of the program on the computer (return: bool)

                process manipulation methods:
                    start: method used for start the application, if it is authorized (return: bool)
                    stop: method used for ask to the application to stop (return: bool (True if the program is ended by the method))
                    kill: method used for stop immediately the application, on_stop is not executed (return: bool (True if the program is ended by the method))
                    prepare_start: method used by start and restart for check the authorization and create the command (return: bool)
                    finish_stop: method used by stop and kill for remember that the end of the program was asked (return: None)
                    restart: method used for stop the application and start it again, if it is authorized (return: bool)
    """

    def __init__(self, processPid: int = UNKNOWN_PROCESS_PID, processCommand: list = None, processDirectory: str = "", includeProcessorUsage: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ApplicationProcess", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ApplicationProcess", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SennaProcess.__init__(self,
                                  processPid=processPid,
                                  processCommand=processCommand,
                                  processDirectory=processDirectory,
                                  includeProcessorUsage=includeProcessorUsage,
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

            # identity of the last program stopped by senna: its end is not a crash
            self._stoppedIdentity = ""

        except Exception as error:
            raise error

    ###methods###
    """get methods"""
    def get_application_state(self):
        """
            method used for get the state of the application at the last refresh
            (the exit code of a program started before the last start of senna is unknown: the file written by the application tells if its end was normal)

                return:
                    str (one of APPLICATION_STATES)
        """
        state = APPLICATION_CRASHED

        if self.processIsRunning:
            state = APPLICATION_RUNNING
        elif self.processPid == UNKNOWN_PROCESS_PID or self.processExitCode == 0:
            state = APPLICATION_STOPPED
        elif self._stoppedIdentity != "" and self._stoppedIdentity == self.processIdentity:
            state = APPLICATION_STOPPED
        elif self.processExitCode is None and ApplicationTool.is_running_file_present(self.processDirectory, self.processIdentity) == False:
            state = APPLICATION_STOPPED

        return state

    """refresh methods"""
    def refresh(self):
        """
            method used for search again the informations of the program on the computer
            (if the known program is ended, the application is searched: it can be started by another program of senna)

                return:
                    bool (True if the search was done, processIsRunning allow to know if the program is in progress)
        """
        success = SennaProcess.refresh(self)

        if self.readOnly == False and self.processIsRunning == False:
            applicationDirectory = self.processDirectory
            foundPid = ApplicationTool.find_application_process(applicationDirectory)

            if foundPid != UNKNOWN_PROCESS_PID:
                self.processPid = foundPid

                # the application can work in another folder: its own folder must stay known
                self._processDirectory = applicationDirectory
                success = True

        return success

    """process manipulation methods"""
    def start(self):
        """
            method used for start the application, in its own program: if it crashes, senna continues

                return:
                    bool (False if the application is not authorized, if it is already in progress or if it can not be started)
        """
        success = False

        if self.prepare_start():
            success = SennaProcess.start(self)

        return success

    def prepare_start(self):
        """
            method used by start and restart for check the authorization, and create the command from the authorized content

                return:
                    bool
        """
        isReady = False

        if self.readOnly == False and ApplicationTool.is_application_authorized(self.processDirectory):
            command = ApplicationTool.get_application_command(self.processDirectory)

            if command != []:
                self.processCommand = command
                isReady = True

        return isReady

    def stop(self, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for ask to the application to stop: it executes on_stop, then its program ends
            (forceStop: True for kill the program if it does not stop by itself)

                return:
                    bool (True if the program is ended by the method)
        """
        success = False

        if self.check_manipulation_conformity() and ProcessTool.process_exists(self.processPid, self.processIdentity):
            identity = self.processIdentity

            if ApplicationTool.ask_application_to_stop(self.processDirectory, self.processPid, identity):
                success = ProcessTool.wait_process(self.processPid, identity, timeout)

                if success == False and forceStop == True:
                    success = SennaProcess.kill(self, timeout)
            else:
                # the data folder can not be written: same request as for the other programs
                success = SennaProcess.stop(self, timeout, forceStop)

            self.finish_stop(success, identity)

        return success

    def kill(self, timeout: float = PROCESS_STOP_TIMEOUT):
        """
            method used for stop immediately the application: it can not save its work, and on_stop is not executed

                return:
                    bool (True if the program is ended by the method)
        """
        identity = self.processIdentity
        success = SennaProcess.kill(self, timeout)
        self.finish_stop(success, identity)

        return success

    def finish_stop(self, isStopped: bool, processIdentity: str):
        """
            method used by stop and kill for remember that the end of the program was asked, and remove its files

                return:
                    None
        """
        if isStopped:
            self._stoppedIdentity = processIdentity
            ApplicationTool.remove_stop_file(self.processDirectory)
            ApplicationTool.remove_running_file(self.processDirectory)

        # a locked class does nothing here
        self.refresh()

    def restart(self, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for stop the application and start it again: it is not stopped if it is not authorized

                return:
                    bool (True if the program is started again)
        """
        success = False

        if self.prepare_start():
            success = SennaProcess.restart(self, timeout, forceStop)

        return success
