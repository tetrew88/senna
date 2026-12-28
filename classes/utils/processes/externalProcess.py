"""core imports"""
from classes.utils.processes.process import *
from classes.tools.processTools.processTool import ProcessTool

"""basic values"""
BASIC_DESCRIPTION = "instance of external process"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a program which was not started by senna, searched with the ProcessTool"

class ExternalProcess(Process):
    """
        class contained all informations of a program which was not started by senna, searched with the ProcessTool:

            (it was started by the system or by the user, or by senna before the mark of the ProcessTool existed)
            (it can be stopped, suspended... like a Process, but never started: a program started by senna is a SennaProcess)

            example:
                for pid in ProcessTool.find_external_processes():
                    print(ExternalProcess(processPid=pid).processName)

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
                    __init_from_dict__: method used for initialize the class from a dict, without search on the computer, written in MainClass (return: ExternalProcess)
                    __init_from_json__: method used for initialize the class from json value, without search on the computer, written in MainClass (return: ExternalProcess)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the computer, written in MainClass (return: ExternalProcess)

                process manipulation methods:
                    start: always refused: a program started by senna is a SennaProcess (return: bool (False))
                    restart: always refused, the program is not stopped: use Process for start again a program of the system (return: bool (False))
    """

    def __init__(self, processPid: int = UNKNOWN_PROCESS_PID, processCommand: list = None, processDirectory: str = "", includeProcessorUsage: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ExternalProcess", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ExternalProcess", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Process.__init__(self,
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

        except Exception as error:
            raise error

    ###methods###
    """process manipulation methods"""
    def start(self):
        """
            method always refused: a program started by senna is a SennaProcess

                return:
                    bool (False)
        """
        return False

    def restart(self, timeout: float = PROCESS_STOP_TIMEOUT, forceStop: bool = False):
        """
            method always refused, the program is not stopped: started again by senna, it would not be an external program anymore
            (use Process for start again a program of the system)

                return:
                    bool (False)
        """
        return False
