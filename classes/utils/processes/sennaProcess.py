"""core imports"""
from classes.utils.processes.process import *
from classes.tools.processTools.processTool import ProcessTool

"""basic values"""
BASIC_DESCRIPTION = "instance of senna process"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a program started by senna, searched with the ProcessTool"

class SennaProcess(Process):
    """
        class contained all informations of a program started by senna, searched with the ProcessTool:

            (the program is recognized by the mark written by start_process of the ProcessTool, even if senna was started again after it)
            (the mark is only an information: any program can write a false one, never use it for give a right)

            example:
                for pid in ProcessTool.find_senna_processes():
                    process = SennaProcess(processPid=pid)
                    print(process.processName, process.sennaProcessStarterName)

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

                senna process informations:
                    sennaProcessStarterName: name of the program of senna which started the program, "" if it is unknown or if the program is not started by senna (str) (readonly)
                    sennaProcessIsChild: allow to know if the program was started by a program of senna, without the ProcessTool: it received the mark of its parent (bool) (readonly)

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
                    get_kept_informations_names: method used for get the names of the informations which are kept when the program ends (return: list(str))
                    search_process_informations: method used for search all the informations of a program on the computer (return: dict)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the computer, written in MainClass (return: SennaProcess)
                    __init_from_json__: method used for initialize the class from json value, without search on the computer, written in MainClass (return: SennaProcess)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the computer, written in MainClass (return: SennaProcess)

                check methods:
                    check_sennaProcessStarterName_conformity: method used for check the conformity of the sennaProcessStarterName attribute (return: bool)
                    check_sennaProcessIsChild_conformity: method used for check the conformity of the sennaProcessIsChild attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_process_informations: method used for set the informations of the program from a dict, without search on the computer (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, processPid: int = UNKNOWN_PROCESS_PID, processCommand: list = None, processDirectory: str = "", includeProcessorUsage: bool = False, id: int = 0, readOnly: bool = True, classType: str = "SennaProcess", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SennaProcess", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

    ###static methods###
    @staticmethod
    def get_kept_informations_names():
        """
            method used for get the names of the informations which are kept when the program ends: they allow to know which program it was

                return:
                    list(str)
        """
        return Process.get_kept_informations_names() + ["sennaProcessStarterName", "sennaProcessIsChild"]

    @staticmethod
    def search_process_informations(processPid: int, processIdentity: str = "", includeProcessorUsage: bool = False):
        """
            method used for search all the informations of a program on the computer with the ProcessTool
            (with an identity, another program which received the same number is not accepted)

                return:
                    dict
        """
        informations = Process.search_process_informations(processPid, processIdentity, includeProcessorUsage)
        informations["sennaProcessStarterName"] = ProcessTool.get_senna_process_starter(processPid, processIdentity)
        informations["sennaProcessIsChild"] = ProcessTool.is_senna_process_child(processPid, processIdentity)

        return informations

    ###Properties###
    @property
    def sennaProcessStarterName(self):
        return self._sennaProcessStarterName

    @sennaProcessStarterName.setter
    def sennaProcessStarterName(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def sennaProcessIsChild(self):
        return self._sennaProcessIsChild

    @sennaProcessIsChild.setter
    def sennaProcessIsChild(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_sennaProcessStarterName_conformity(self):
        """
            method used for check the sennaProcessStarterName attribute conformity

                return:
                    bool
        """
        sennaProcessStarterNameIsConform = False

        if self.sennaProcessStarterName == "" or ProcessTool.check_program_name_conformity(self.sennaProcessStarterName):
            sennaProcessStarterNameIsConform = True

        return sennaProcessStarterNameIsConform

    def check_sennaProcessIsChild_conformity(self):
        """
            method used for check the sennaProcessIsChild attribute conformity

                return:
                    bool
        """
        sennaProcessIsChildIsConform = False

        if self.check_attribute_type_conformity(self.sennaProcessIsChild, bool):
            sennaProcessIsChildIsConform = True

        return sennaProcessIsChildIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Process.check_attributes_conformity(self):
            if self.check_sennaProcessStarterName_conformity() and self.check_sennaProcessIsChild_conformity():
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_process_informations(self, data: dict):
        """
            method used for set the informations of the program from a dict, without search on the computer

                return:
                    bool
        """
        if (data["sennaProcessStarterName"] == "" or ProcessTool.check_program_name_conformity(data["sennaProcessStarterName"])) == False:
            raise TypeError("sennaProcessStarterName must be a short text without invisible character")

        if self.check_attribute_type_conformity(data["sennaProcessIsChild"], bool) == False:
            raise TypeError("sennaProcessIsChild must be bool")

        # the mother checks and sets its own informations
        success = Process.restore_process_informations(self, data)
        self._sennaProcessStarterName = data["sennaProcessStarterName"]
        self._sennaProcessIsChild = data["sennaProcessIsChild"]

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
            superData = Process.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'sennaProcessStarterName': self.sennaProcessStarterName,
                    'sennaProcessIsChild': self.sennaProcessIsChild
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class
            (processCommand is not written: its arguments can contain a password)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{Process.__str__(self)}\
                sennaProcessStarterName: {self.sennaProcessStarterName}\n\
                sennaProcessIsChild: {self.sennaProcessIsChild}\n")
        else:
            return NOT_CONFORM_TEXT
