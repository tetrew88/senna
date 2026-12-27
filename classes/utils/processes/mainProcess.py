"""extra import"""
import json

"""core imports"""
from classes.utils.processes.process import *
from classes.tools.processTools.processTool import ProcessTool

"""basic values"""
BASIC_DESCRIPTION = "instance of main process"
BASIC_CLASS_DESCRIPTION = "class contained all informations of the program which executes senna, searched with the ProcessTool"

class MainProcess(Process):
    """
        class contained all informations of the program which executes senna, searched with the ProcessTool:
            heritage:
                MainClass
                Process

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
                    processPid: number of the process (int) (readonly)
                    processCommand: always empty: the current program is never started again by itself (list) (readonly)
                    processDirectory: folder where the program works (str) (readonly)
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
                    __init_from_dict__: method used for initialize the class from a dict, without search on the computer (return: MainProcess)
                    __init_from_json__: method used for initialize the class from json value, without search on the computer (return: MainProcess)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the computer (return: MainProcess)

                refresh methods:
                    refresh: method used for search again the informations of the program which executes senna (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)
    """

    def __init__(self, includeProcessorUsage: bool = False, id: int = 0, readOnly: bool = True, classType: str = "MainProcess", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MainProcess", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # senna is always protected: the stop, kill, restart and suspend methods of the mother give False
            Process.__init__(self,
                             processPid=ProcessTool.get_current_process_pid(),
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

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict, without search on the computer, the saved informations are kept

                return:
                    MainProcess
        """
        self = False

        try:
            if MainProcess.check_attribute_type_conformity(data, dict):
                try:
                    self = MainProcess(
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
                    MainProcess
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = MainProcess.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    MainProcess
        """
        self = dictData = False

        try:
            if MainProcess.check_attribute_type_conformity(data, bytes):
                self = MainProcess.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def processPid(self):
        return self._processPid

    @processPid.setter
    def processPid(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processCommand(self):
        return self._processCommand.copy()

    @processCommand.setter
    def processCommand(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processDirectory(self):
        return self._processDirectory

    @processDirectory.setter
    def processDirectory(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """refresh methods"""
    def refresh(self):
        """
            method used for search again the informations of the program which executes senna
            (always the current program, even if the class was loaded from the data of an older one)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            self.search_and_restore_informations(ProcessTool.get_current_process_pid())
            self.update_update_informations()
            success = True

        return success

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
                # the other informations are searched on the computer: they can not be chosen
                if "includeProcessorUsage" in updateData.keys():
                    self.includeProcessorUsage = updateData["includeProcessorUsage"]
                    success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success