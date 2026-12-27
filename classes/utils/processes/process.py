"""extra import"""
import json
import os
from datetime import datetime

"""core imports"""
from globalValues import UNKNOWN_PROCESS_PID
from globalValues import PROCESS_STOP_TIMEOUT
from classes.mainClass import *
from classes.tools.processTools.processTool import ProcessTool

"""basic values"""
BASIC_DESCRIPTION = "instance of process"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a program of the computer, searched and manipulated with the ProcessTool"

class Process(MainClass):
    """
        class contained all informations of a program of the computer, searched and manipulated with the ProcessTool:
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

                processPid: int
                processCommand: list
                processDirectory: str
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

                process informations (snapshot of the program at the last search, the last known informations are kept when the program ends):
                    processPid: number of the process, UNKNOWN_PROCESS_PID (-1) if the program is not started (int)
                    processCommand: command used for start the program: the program, then each of its arguments ([] if it is unknown), it is never in to_dict, in the events or in the text of the class: an argument can contain a password (list(str))
                    processDirectory: folder where the program is started (command known), or folder where it works (command unknown) (str)
                    includeProcessorUsage: allow to know if the usage of the processor is measured at the next search, the measure is a little long (bool)
                    processIdentity: text which recognizes the program: another program which received the same number does not have the same identity (str) (readonly)
                    processName: name of the program (str) (readonly)
                    processStatus: status of the program given by the computer, "" if it is not in progress (str) (readonly)
                    processUser: name of the user who started the program (str) (readonly)
                    processProgramPath: path of the file of the program (str) (readonly)
                    processIsRunning: allow to know if the program is in progress (bool) (readonly)
                    processIsProtected: allow to know if the program must never be stopped: senna itself or the operating system (bool) (readonly)
                    processMemoryUsage: memory (RAM) used by the program in bytes, -1 if it is unknown (int) (readonly)
                    processProcessorUsage: usage of the processor in percentage of one thread, -1.0 if it is not measured (float) (readonly)
                    processParentPid: number of the process which started the program, UNKNOWN_PROCESS_PID if it is unknown (int) (readonly)
                    processChildrenPids: numbers of the processes started by the program (list(int)) (readonly)
                    processExitCode: code given by the program when it ended, 0 if all is good, None if it is unknown (int or None) (readonly)
                    processStartDatetime: datetime of the start of the program, in UTC (datetime or None) (readonly)
                    processStartDatetimeIsoFormat: iso text in UTC, "" if the start is unknown (str) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, without search on the computer (return: Process)
                    __init_from_json__: method used for initialize the class from json value, without search on the computer (return: Process)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the computer (return: Process)
                    search_process_informations: method used for search all the informations of a program on the computer (return: dict)

                check methods:
                    check_processPid_conformity: method used for check the conformity of the processPid attribute (return: bool)
                    check_processCommand_conformity: method used for check the conformity of the processCommand attribute (return: bool)
                    check_processDirectory_conformity: method used for check the conformity of the processDirectory attribute (return: bool)
                    check_includeProcessorUsage_conformity: method used for check the conformity of the includeProcessorUsage attribute (return: bool)
                    check_processIdentity_conformity: method used for check the conformity of the processIdentity attribute (return: bool)
                    check_processName_conformity: method used for check the conformity of the processName attribute (return: bool)
                    check_processStatus_conformity: method used for check the conformity of the processStatus attribute (return: bool)
                    check_processUser_conformity: method used for check the conformity of the processUser attribute (return: bool)
                    check_processProgramPath_conformity: method used for check the conformity of the processProgramPath attribute (return: bool)
                    check_processIsRunning_conformity: method used for check the conformity of the processIsRunning attribute (return: bool)
                    check_processIsProtected_conformity: method used for check the conformity of the processIsProtected attribute (return: bool)
                    check_processMemoryUsage_conformity: method used for check the conformity of the processMemoryUsage attribute (return: bool)
                    check_processProcessorUsage_conformity: method used for check the conformity of the processProcessorUsage attribute (return: bool)
                    check_processParentPid_conformity: method used for check the conformity of the processParentPid attribute (return: bool)
                    check_processChildrenPids_conformity: method used for check the conformity of the processChildrenPids attribute (return: bool)
                    check_processExitCode_conformity: method used for check the conformity of the processExitCode attribute (return: bool)
                    check_processStartDatetime_conformity: method used for check the conformity of the processStartDatetime attribute (return: bool)
                    check_processStartDatetimeIsoFormat_conformity: method used for check the conformity of the processStartDatetimeIsoFormat attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)
                    check_manipulation_conformity: method used by the manipulation methods for check if they can act on the program (return: bool)

                get methods:
                    get_command_name: method used for get the name of the program written in the command (return: str ("" if the command is unknown))

                restore methods:
                    restore_process_informations: method used for set the informations of the program from a dict, without search on the computer (return: bool)

                refresh methods:
                    search_and_restore_informations: method used for search the informations of a program on the computer and set them in the class (return: bool)
                    refresh: method used for search again the informations of the program on the computer (return: bool (True if the search was done, processIsRunning allow to know if the program is in progress))

                process manipulation methods:
                    start: method used for start the program with its command (return: bool (False if the program is already in progress or if it can not be started))
                    stop: method used for ask to the program to stop, see stop_process of the ProcessTool (return: bool (True if the program is ended by the method))
                    kill: method used for stop immediately the program, it can not save its work (return: bool (True if the program is ended by the method))
                    restart: method used for stop the program and start it again (return: bool (True if the program is started again))
                    suspend: method used for suspend the program: it stays in memory but it does nothing until resume (return: bool (True if the program is suspended))
                    resume: method used for resume the suspended program (return: bool (True if the program works again, False if it was not suspended))
                    wait: method used for wait for the end of the program: senna does nothing else during this time (return: bool (True if the program is ended))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
                    clone: method used for clone the class: same content, new uuid and new datetimes (return: class instance (False if the class is not conform))
    """

    def __init__(self, processPid: int = UNKNOWN_PROCESS_PID, processCommand: list = None, processDirectory: str = "", includeProcessorUsage: bool = False, id: int = 0, readOnly: bool = True, classType: str = "Process", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Process", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if processPid == UNKNOWN_PROCESS_PID or ProcessTool.check_pid_conformity(processPid):
                if processCommand is None or processCommand == [] or ProcessTool.check_command_conformity(processCommand):
                    if self.check_attribute_type_conformity(processDirectory, str):
                        if self.check_attribute_type_conformity(includeProcessorUsage, bool):
                            # copy: the list given can be changed later without effect on the class
                            if processCommand is None:
                                self._processCommand = []
                            else:
                                self._processCommand = processCommand.copy()

                            self._processDirectory = processDirectory
                            self._includeProcessorUsage = includeProcessorUsage
                            self.search_and_restore_informations(processPid)
                        else:
                            raise TypeError("includeProcessorUsage must be bool")
                    else:
                        raise TypeError("processDirectory must be str")
                else:
                    raise TypeError("processCommand must be list of str: the program, then its arguments")
            else:
                raise TypeError("processPid must be the number of a process")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict, without search on the computer (the command is not in the data)

                return:
                    Process
        """
        self = False

        try:
            if Process.check_attribute_type_conformity(data, dict):
                try:
                    self = Process(
                        id=data["id"],
                        includeProcessorUsage=data["includeProcessorUsage"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        classId=data["classId"],
                        classCode=data["classCode"],
                        classLevel=data["classLevel"],
                        className=data["className"],
                        classDescription=data["classDescription"],
                        description=data["description"],
                        extraData=data["extraData"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        tags=data["tags"],
                        sourceName=data["sourceName"],
                        timeToLive=data["timeToLive"],
                        priority=data["priority"]
                    )
                    self.restore_process_informations(data)
                    self.restore_identity(data)
                except Exception as error:
                    raise error
            else:
                raise TypeError("data must be dict")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_json__(data):
        """
            method used for init the class from a json value

                return:
                    Process
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = Process.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    Process
        """
        self = dictData = False

        try:
            if Process.check_attribute_type_conformity(data, bytes):
                self = Process.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def search_process_informations(processPid: int, processIdentity: str = "", includeProcessorUsage: bool = False):
        """
            method used for search all the informations of a program on the computer with the ProcessTool
            (with an identity, another program which received the same number is not accepted)

                return:
                    dict
        """
        informations = ProcessTool.get_process_informations(processPid, processIdentity, includeProcessorUsage)
        startDatetime = informations.get("startDatetime", None)

        return {
            'processPid': processPid,
            'processIdentity': informations.get("identity", ""),
            'processName': informations.get("name", ""),
            'processStatus': informations.get("status", ""),
            'processUser': informations.get("user", ""),
            'processProgramPath': informations.get("programPath", ""),
            'processDirectory': informations.get("directory", ""),
            'processIsRunning': informations != {},
            'processIsProtected': informations.get("isProtected", False),
            'processMemoryUsage': informations.get("memoryUsage", -1),
            'processProcessorUsage': informations.get("processorUsage", -1.0),
            'processParentPid': informations.get("parentPid", UNKNOWN_PROCESS_PID),
            'processChildrenPids': informations.get("childrenPids", []),
            'processExitCode': ProcessTool.get_process_exit_code(processPid, processIdentity),
            'processStartDatetimeIsoFormat': startDatetime.isoformat() if startDatetime is not None else ""
        }

    ###Properties###
    @property
    def processPid(self):
        return self._processPid

    @processPid.setter
    def processPid(self, value):
        if self.readOnly == False:
            if value == UNKNOWN_PROCESS_PID or ProcessTool.check_pid_conformity(value):
                self.search_and_restore_informations(value)
                self.update_update_informations()
            else:
                raise TypeError("processPid must be the number of a process")
        else:
            raise PermissionError("readOnly class")

    @property
    def processCommand(self):
        # a copy is given: its modification has no effect on the class
        return self._processCommand.copy()

    @processCommand.setter
    def processCommand(self, value):
        if self.readOnly == False:
            if value == [] or ProcessTool.check_command_conformity(value):
                self._processCommand = value.copy()

                # the name of a program which is not started is only known by its command
                if self.processPid == UNKNOWN_PROCESS_PID:
                    self._processName = self.get_command_name()

                self.update_update_informations()
            else:
                raise TypeError("processCommand must be list of str: the program, then its arguments")
        else:
            raise PermissionError("readOnly class")

    @property
    def processDirectory(self):
        return self._processDirectory

    @processDirectory.setter
    def processDirectory(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._processDirectory = value
                self.update_update_informations()
            else:
                raise TypeError("processDirectory must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def includeProcessorUsage(self):
        return self._includeProcessorUsage

    @includeProcessorUsage.setter
    def includeProcessorUsage(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._includeProcessorUsage = value
                self.update_update_informations()
            else:
                raise TypeError("includeProcessorUsage must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def processIdentity(self):
        return self._processIdentity

    @processIdentity.setter
    def processIdentity(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processName(self):
        return self._processName

    @processName.setter
    def processName(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processStatus(self):
        return self._processStatus

    @processStatus.setter
    def processStatus(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processUser(self):
        return self._processUser

    @processUser.setter
    def processUser(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processProgramPath(self):
        return self._processProgramPath

    @processProgramPath.setter
    def processProgramPath(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processIsRunning(self):
        return self._processIsRunning

    @processIsRunning.setter
    def processIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processIsProtected(self):
        return self._processIsProtected

    @processIsProtected.setter
    def processIsProtected(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processMemoryUsage(self):
        return self._processMemoryUsage

    @processMemoryUsage.setter
    def processMemoryUsage(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processProcessorUsage(self):
        return self._processProcessorUsage

    @processProcessorUsage.setter
    def processProcessorUsage(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processParentPid(self):
        return self._processParentPid

    @processParentPid.setter
    def processParentPid(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processChildrenPids(self):
        # a copy is given: its modification has no effect on the class
        return self._processChildrenPids.copy()

    @processChildrenPids.setter
    def processChildrenPids(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processExitCode(self):
        return self._processExitCode

    @processExitCode.setter
    def processExitCode(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processStartDatetime(self):
        return self._processStartDatetime

    @processStartDatetime.setter
    def processStartDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processStartDatetimeIsoFormat(self):
        isoFormat = ""

        if self.processStartDatetime is not None:
            isoFormat = self.processStartDatetime.isoformat()

        return isoFormat

    @processStartDatetimeIsoFormat.setter
    def processStartDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_processPid_conformity(self):
        """
            method used for check the processPid attribute conformity

                return:
                    bool
        """
        processPidIsConform = False

        if self.check_attribute_type_conformity(self.processPid, int):
            processPidIsConform = True

        return processPidIsConform

    def check_processCommand_conformity(self):
        """
            method used for check the processCommand attribute conformity

                return:
                    bool
        """
        processCommandIsConform = False

        if self.check_attribute_type_conformity(self.processCommand, list) and all(self.check_attribute_type_conformity(element, str) for element in self.processCommand):
            processCommandIsConform = True

        return processCommandIsConform

    def check_processDirectory_conformity(self):
        """
            method used for check the processDirectory attribute conformity

                return:
                    bool
        """
        processDirectoryIsConform = False

        if self.check_attribute_type_conformity(self.processDirectory, str):
            processDirectoryIsConform = True

        return processDirectoryIsConform

    def check_includeProcessorUsage_conformity(self):
        """
            method used for check the includeProcessorUsage attribute conformity

                return:
                    bool
        """
        includeProcessorUsageIsConform = False

        if self.check_attribute_type_conformity(self.includeProcessorUsage, bool):
            includeProcessorUsageIsConform = True

        return includeProcessorUsageIsConform

    def check_processIdentity_conformity(self):
        """
            method used for check the processIdentity attribute conformity

                return:
                    bool
        """
        processIdentityIsConform = False

        if self.check_attribute_type_conformity(self.processIdentity, str):
            processIdentityIsConform = True

        return processIdentityIsConform

    def check_processName_conformity(self):
        """
            method used for check the processName attribute conformity

                return:
                    bool
        """
        processNameIsConform = False

        if self.check_attribute_type_conformity(self.processName, str):
            processNameIsConform = True

        return processNameIsConform

    def check_processStatus_conformity(self):
        """
            method used for check the processStatus attribute conformity

                return:
                    bool
        """
        processStatusIsConform = False

        if self.check_attribute_type_conformity(self.processStatus, str):
            processStatusIsConform = True

        return processStatusIsConform

    def check_processUser_conformity(self):
        """
            method used for check the processUser attribute conformity

                return:
                    bool
        """
        processUserIsConform = False

        if self.check_attribute_type_conformity(self.processUser, str):
            processUserIsConform = True

        return processUserIsConform

    def check_processProgramPath_conformity(self):
        """
            method used for check the processProgramPath attribute conformity

                return:
                    bool
        """
        processProgramPathIsConform = False

        if self.check_attribute_type_conformity(self.processProgramPath, str):
            processProgramPathIsConform = True

        return processProgramPathIsConform

    def check_processIsRunning_conformity(self):
        """
            method used for check the processIsRunning attribute conformity

                return:
                    bool
        """
        processIsRunningIsConform = False

        if self.check_attribute_type_conformity(self.processIsRunning, bool):
            processIsRunningIsConform = True

        return processIsRunningIsConform

    def check_processIsProtected_conformity(self):
        """
            method used for check the processIsProtected attribute conformity

                return:
                    bool
        """
        processIsProtectedIsConform = False

        if self.check_attribute_type_conformity(self.processIsProtected, bool):
            processIsProtectedIsConform = True

        return processIsProtectedIsConform

    def check_processMemoryUsage_conformity(self):
        """
            method used for check the processMemoryUsage attribute conformity

                return:
                    bool
        """
        processMemoryUsageIsConform = False

        if self.check_attribute_type_conformity(self.processMemoryUsage, int):
            processMemoryUsageIsConform = True

        return processMemoryUsageIsConform

    def check_processProcessorUsage_conformity(self):
        """
            method used for check the processProcessorUsage attribute conformity

                return:
                    bool
        """
        processProcessorUsageIsConform = False

        if self.check_attribute_type_conformity(self.processProcessorUsage, float):
            processProcessorUsageIsConform = True

        return processProcessorUsageIsConform

    def check_processParentPid_conformity(self):
        """
            method used for check the processParentPid attribute conformity

                return:
                    bool
        """
        processParentPidIsConform = False

        if self.check_attribute_type_conformity(self.processParentPid, int):
            processParentPidIsConform = True

        return processParentPidIsConform

    def check_processChildrenPids_conformity(self):
        """
            method used for check the processChildrenPids attribute conformity

                return:
                    bool
        """
        processChildrenPidsIsConform = False

        if self.check_attribute_type_conformity(self.processChildrenPids, list) and all(self.check_attribute_type_conformity(pid, int) for pid in self.processChildrenPids):
            processChildrenPidsIsConform = True

        return processChildrenPidsIsConform

    def check_processExitCode_conformity(self):
        """
            method used for check the processExitCode attribute conformity

                return:
                    bool
        """
        processExitCodeIsConform = False

        if self.processExitCode is None or self.check_attribute_type_conformity(self.processExitCode, int):
            processExitCodeIsConform = True

        return processExitCodeIsConform

    def check_processStartDatetime_conformity(self):
        """
            method used for check the processStartDatetime attribute conformity

                return:
                    bool
        """
        processStartDatetimeIsConform = False

        if self.processStartDatetime is None or self.check_attribute_type_conformity(self.processStartDatetime, datetime):
            processStartDatetimeIsConform = True

        return processStartDatetimeIsConform

    def check_processStartDatetimeIsoFormat_conformity(self):
        """
            method used for check the processStartDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        processStartDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.processStartDatetimeIsoFormat, str):
            processStartDatetimeIsoFormatIsConform = True

        return processStartDatetimeIsoFormatIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_processPid_conformity() and self.check_processCommand_conformity()
                    and self.check_processDirectory_conformity() and self.check_includeProcessorUsage_conformity()
                    and self.check_processIdentity_conformity() and self.check_processName_conformity()
                    and self.check_processStatus_conformity() and self.check_processUser_conformity()
                    and self.check_processProgramPath_conformity() and self.check_processIsRunning_conformity()
                    and self.check_processIsProtected_conformity() and self.check_processMemoryUsage_conformity()
                    and self.check_processProcessorUsage_conformity() and self.check_processParentPid_conformity()
                    and self.check_processChildrenPids_conformity() and self.check_processExitCode_conformity()
                    and self.check_processStartDatetime_conformity() and self.check_processStartDatetimeIsoFormat_conformity()):
                attributesAreConform = True

        return attributesAreConform

    def check_manipulation_conformity(self):
        """
            method used by the manipulation methods for check if they can act on the program
            (without identity, the program would not be recognized with certainty: it is never touched)

                return:
                    bool
        """
        manipulationIsConform = False

        if self.readOnly == False:
            if self.processPid != UNKNOWN_PROCESS_PID and self.processIdentity != "":
                manipulationIsConform = True

        return manipulationIsConform

    """get methods"""
    def get_command_name(self):
        """
            method used for get the name of the program written in the command

                return:
                    str ("" if the command is unknown)
        """
        commandName = ""

        if len(self._processCommand) > 0:
            commandName = os.path.basename(self._processCommand[0])

        return commandName

    """restore methods"""
    def restore_process_informations(self, data: dict):
        """
            method used for set the informations of the program from a dict, without search on the computer

                return:
                    bool
        """
        startDatetime = None

        for key in ["processDirectory", "processIdentity", "processName", "processStatus", "processUser", "processProgramPath", "processStartDatetimeIsoFormat"]:
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

        for key in ["processIsRunning", "processIsProtected"]:
            if self.check_attribute_type_conformity(data[key], bool) == False:
                raise TypeError(f"{key} must be bool")

        for key in ["processPid", "processMemoryUsage", "processParentPid"]:
            if self.check_attribute_type_conformity(data[key], int) == False:
                raise TypeError(f"{key} must be int")

        if self.check_attribute_type_conformity(data["processProcessorUsage"], float) == False:
            raise TypeError("processProcessorUsage must be float")

        if self.check_attribute_type_conformity(data["processChildrenPids"], list) == False or all(self.check_attribute_type_conformity(pid, int) for pid in data["processChildrenPids"]) == False:
            raise TypeError("processChildrenPids must be list of int")

        if data["processExitCode"] is not None and self.check_attribute_type_conformity(data["processExitCode"], int) == False:
            raise TypeError("processExitCode must be int or None")

        if data["processStartDatetimeIsoFormat"] != "":
            startDatetime = self.get_utc_datetime_from_iso_format(data["processStartDatetimeIsoFormat"])

        self._processPid = data["processPid"]
        self._processDirectory = data["processDirectory"]
        self._processIdentity = data["processIdentity"]
        self._processName = data["processName"]
        self._processStatus = data["processStatus"]
        self._processUser = data["processUser"]
        self._processProgramPath = data["processProgramPath"]
        self._processIsRunning = data["processIsRunning"]
        self._processIsProtected = data["processIsProtected"]
        self._processMemoryUsage = data["processMemoryUsage"]
        self._processProcessorUsage = data["processProcessorUsage"]
        self._processParentPid = data["processParentPid"]
        self._processChildrenPids = data["processChildrenPids"].copy()
        self._processExitCode = data["processExitCode"]
        self._processStartDatetime = startDatetime

        return True

    """refresh methods"""
    def search_and_restore_informations(self, processPid: int, processIdentity: str = ""):
        """
            method used for search the informations of a program on the computer and set them in the class

                return:
                    bool
        """
        informations = self.search_process_informations(processPid, processIdentity, self.includeProcessorUsage)

        # the same program is ended: its last known informations allow to know which program it was
        if processIdentity != "" and informations["processIsRunning"] == False:
            for key in ["processIdentity", "processName", "processUser", "processProgramPath", "processDirectory", "processParentPid", "processStartDatetimeIsoFormat"]:
                informations[key] = getattr(self, key)

        if informations["processName"] == "":
            informations["processName"] = self.get_command_name()

        # the program can change its folder: the folder chosen for start it must stay the same
        if len(self._processCommand) > 0 or informations["processDirectory"] == "":
            informations["processDirectory"] = self.processDirectory

        return self.restore_process_informations(informations)

    def refresh(self):
        """
            method used for search again the informations of the program on the computer

                return:
                    bool (True if the search was done, processIsRunning allow to know if the program is in progress)
        """
        success = False

        if self.readOnly == False and self.processPid != UNKNOWN_PROCESS_PID:
            self.search_and_restore_informations(self.processPid, self.processIdentity)
            self.update_update_informations()
            success = True

        return success

    """process manipulation methods"""
    def start(self):
        """
            method used for start the program with its command
            (a program which ends just after its start gives True: processIsRunning and processExitCode allow to know it)

                return:
                    bool (False if the program is already in progress or if it can not be started)
        """
        success = False

        if self.readOnly == False and len(self._processCommand) > 0:
            self.refresh()

            if self.processIsRunning == False:
                newPid = ProcessTool.start_process(self.processCommand, self.processDirectory)

                if newPid != UNKNOWN_PROCESS_PID:
                    self.processPid = newPid

                    # the program is already ended: its identity was kept by the tool
                    if self.processIdentity == "":
                        self._processIdentity = ProcessTool.get_started_process_identity(newPid)

                    success = True

        return success

    def stop(self, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for ask to the program to stop, see stop_process of the ProcessTool
            (forceStop: True for kill the program if it does not stop by itself)

                return:
                    bool (True if the program is ended by the method)
        """
        success = False

        if self.check_manipulation_conformity():
            success = ProcessTool.stop_process(self.processPid, self.processIdentity, timeout, forceStop)
            self.refresh()

        return success

    def kill(self, timeout: float = PROCESS_STOP_TIMEOUT):
        """
            method used for stop immediately the program, it can not save its work

                return:
                    bool (True if the program is ended by the method)
        """
        success = False

        if self.check_manipulation_conformity():
            success = ProcessTool.kill_process(self.processPid, self.processIdentity, timeout)
            self.refresh()

        return success

    def restart(self, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method used for stop the program and start it again
                - with a command: a program which is already ended is only started
                - without command: the command is read on the computer, the program must be in progress
            (the program is not stopped if it can not be started again)

                return:
                    bool (True if the program is started again)
        """
        success = False

        if self.readOnly == False:
            if len(self._processCommand) > 0:
                self.refresh()

                if ProcessTool.can_command_be_started(self.processCommand, self.processDirectory):
                    if self.processIsRunning == False or self.stop(timeout, forceStop):
                        success = self.start()

            elif self.check_manipulation_conformity():
                newPid = ProcessTool.restart_process(self.processPid, self.processIdentity, timeout, forceStop)

                if newPid != UNKNOWN_PROCESS_PID:
                    self.processPid = newPid
                    success = True
                else:
                    self.refresh()

        return success

    def suspend(self):
        """
            method used for suspend the program: it stays in memory but it does nothing until resume

                return:
                    bool (True if the program is suspended)
        """
        success = False

        if self.check_manipulation_conformity():
            success = ProcessTool.suspend_process(self.processPid, self.processIdentity)
            self.refresh()

        return success

    def resume(self):
        """
            method used for resume the suspended program

                return:
                    bool (True if the program works again, False if it was not suspended)
        """
        success = False

        if self.check_manipulation_conformity():
            success = ProcessTool.resume_process(self.processPid, self.processIdentity)
            self.refresh()

        return success

    def wait(self, timeout: float = None):
        """
            method used for wait for the end of the program: senna does nothing else during this time
            (timeout: maximum duration in seconds, None for wait without limit)

                return:
                    bool (True if the program is ended)
        """
        isEnded = False

        if self.check_manipulation_conformity():
            isEnded = ProcessTool.wait_process(self.processPid, self.processIdentity, timeout)
            self.refresh()

        return isEnded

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
                # processPid at the end: the search uses the other values
                for key in ["includeProcessorUsage", "processCommand", "processDirectory", "processPid"]:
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
            (processCommand is not given: its arguments can contain a password)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'processPid': self.processPid,
                    'processDirectory': self.processDirectory,
                    'includeProcessorUsage': self.includeProcessorUsage,
                    'processIdentity': self.processIdentity,
                    'processName': self.processName,
                    'processStatus': self.processStatus,
                    'processUser': self.processUser,
                    'processProgramPath': self.processProgramPath,
                    'processIsRunning': self.processIsRunning,
                    'processIsProtected': self.processIsProtected,
                    'processMemoryUsage': self.processMemoryUsage,
                    'processProcessorUsage': self.processProcessorUsage,
                    'processParentPid': self.processParentPid,
                    'processChildrenPids': self.processChildrenPids,
                    'processExitCode': self.processExitCode,
                    'processStartDatetimeIsoFormat': self.processStartDatetimeIsoFormat
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad
            (processCommand is not in the data: the class keeps its own command)

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.includeProcessorUsage = data['includeProcessorUsage']
                    self.restore_process_informations(data)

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
            (processCommand is not written: its arguments can contain a password)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                processPid: {self.processPid}\n\
                processDirectory: {self.processDirectory}\n\
                includeProcessorUsage: {self.includeProcessorUsage}\n\
                processIdentity: {self.processIdentity}\n\
                processName: {self.processName}\n\
                processStatus: {self.processStatus}\n\
                processUser: {self.processUser}\n\
                processProgramPath: {self.processProgramPath}\n\
                processIsRunning: {self.processIsRunning}\n\
                processIsProtected: {self.processIsProtected}\n\
                processMemoryUsage: {self.processMemoryUsage}\n\
                processProcessorUsage: {self.processProcessorUsage}\n\
                processParentPid: {self.processParentPid}\n\
                processChildrenPids: {self.processChildrenPids}\n\
                processExitCode: {self.processExitCode}\n\
                processStartDatetimeIsoFormat: {self.processStartDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT

    def clone(self, readOnly: bool = None):
        """
            method used for clone the class: same content, new uuid and new datetimes
            (processCommand is not in to_dict: it is copied here)

                return:
                    class instance (False if the class is not conform)
        """
        clone = MainClass.clone(self, readOnly)

        if self.check_attribute_type_conformity(clone, Process):
            clone._processCommand = self.processCommand

        return clone