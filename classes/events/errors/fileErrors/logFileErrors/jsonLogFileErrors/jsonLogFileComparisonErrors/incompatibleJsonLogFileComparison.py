"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.incompatibleJsonFileComparison import *
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.incompatibleLogFileComparison import *
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.jsonLogFileComparisonError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of incompatible json log file comparison error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a incompatible json log file comparison error"

class IncompatibleJsonLogFileComparison(IncompatibleJsonFileComparison, IncompatibleLogFileComparison, JsonLogFileComparisonError):
    """
        class contained all basic information/functinality of a incompatible json log file comparison error:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassComparisonEvent
                ClassComparisonError
                FileEvent
                FileError
                FileComparisonError
                IncompatibleFileComparison
                JsonFileEvent
                JsonFileError
                JsonFileComparisonError
                IncompatibleJsonFileComparison
                LogFileEvent
                LogFileError
                LogFileComparisonError
                IncompatibleLogFileComparison
                JsonLogFileEvent
                JsonLogFileError
                JsonLogFileComparisonError

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int
                priority: int

                eventId: int
                eventType: str
                event: str
                subEvent: str
                eventDatetime: datetime
                eventCode: int
                eventLevel: int (0: default, 1: low, 2: medium, 3: high)
                processed: bool

                targetId: int
                targetClassUuid: str
                targetClassName: str
                targetClassId: int
                targetClassCode: int

                targetFilePath: str
                targetFileName: str
                targetFileSize: int
                targetFileChecksum: str

                targetJsonIsValid: bool
                targetJsonRootType: str
                targetJsonLength: int

                targetLogIsValid: bool
                targetLogEntryCount: int
                targetLogDamagedLineCount: int

                comparedId: int
                comparedClassUuid: str
                comparedClassName: str
                comparedClassId: int
                comparedClassCode: int

            properties:
                readOnly: allow to know is the class was lock (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: uuid of the element (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: time validity of the element (int(0: immortal))
                    instantiationDatetime: datetime creation of the class (datetime) (readonly)
                    strInstantiationDatetime (str) (readonly)
                    instantiationDatetimeIsoFormat (str) (readonly)

                    update informations:
                        instanceVersion: instanceVersion of the class (int)
                        lastModificationDatetime: datetime of the last modification of the class (datetime)
                        strLastModificationDatetime (str) (readonly)
                        lastModificationDatetimeIsoFormat (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                event informations:
                    eventId: id of the event (int)
                    eventType: type of the event (str)
                    event: event (str)
                    subEvent: sub event (str)
                    eventDatetime: datetime of the event (datetime) (readonly)
                    strEventDatetime (str) (readonly)
                    eventDatetimeIsoFormat (str) (readonly)
                    eventCode: code of the event (int)
                    eventLevel: level of the event (int (0: default: 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed (bool)

                target information:
                    targetId: id of the primary target json log file involved in the incompatible comparison (int)
                    targetClassUuid: uuid of the primary target json log file (str)
                    targetClassName: class name of the primary target json log file (str)
                    targetClassId: class id of the primary target json log file (int)
                    targetClassCode: class code of the primary target json log file (int)

                target file information:
                    targetFilePath: filePath of the target file (str)
                    targetFileName: fileName of the target file (str)
                    targetFileSize: fileSize of the target file (int(-1: file not found))
                    targetFileChecksum: fileChecksum of the target file (str)

                target json information (never the content of the entries):
                    targetJsonIsValid: jsonIsValid of the target json log file (bool)
                    targetJsonRootType: jsonRootType of the target json log file (str("lines", "": log not analyzed))
                    targetJsonLength: jsonLength of the target json log file (int(number of entries, -1: log not analyzed))

                target log information (never the content of the entries):
                    targetLogIsValid: logIsValid of the target json log file (bool)
                    targetLogEntryCount: logEntryCount of the target json log file (int(-1: log not analyzed))
                    targetLogDamagedLineCount: logDamagedLineCount of the target json log file (int(-1: log not analyzed))

                compared information:
                    comparedId: id of the secondary compared json log file (int)
                    comparedClassUuid: uuid of the secondary compared json log file (str)
                    comparedClassName: class name of the secondary compared json log file (str)
                    comparedClassId: class id of the secondary compared json log file (int)
                    comparedClassCode: class code of the secondary compared json log file (int)

                extra:
                    description: description element (str)
                    extraData: used for stock extra data of the element(dict)
                    tags: list of tag (list(str))
                    checksum: checksum of the class (str)
                    priority: priority of the element (int (0: default 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform (bool) (readOnly)
                    isExpired: allow to know if the class is expired (bool) (readOnly)

            methods:
                __init__: init of the class

                static methods:
                    check_attribute_type_conformity: method used for check the conformity of an attribute (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict (return: IncompatibleJsonLogFileComparison)
                    __init_from_json__: method used for initialize the class from json value (return: IncompatibleJsonLogFileComparison)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: IncompatibleJsonLogFileComparison)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetJsonIsValid: bool = False, targetJsonRootType: str = "", targetJsonLength: int = -1, targetLogIsValid: bool = False, targetLogEntryCount: int = -1, targetLogDamagedLineCount: int = -1, targetFilePath: str = "", targetFileName: str = "", targetFileSize: int = -1, targetFileChecksum: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "jsonLogFileComparisonError", event: str = "incompatible json log file comparison", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_NOT_CONFORM, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "IncompatibleJsonLogFileComparison", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "IncompatibleJsonLogFileComparison", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            IncompatibleJsonFileComparison.__init__(self,
                                                    comparedId=comparedId,
                                                    comparedClassUuid=comparedClassUuid,
                                                    comparedClassName=comparedClassName,
                                                    comparedClassId=comparedClassId,
                                                    comparedClassCode=comparedClassCode,
                                                    targetJsonIsValid=targetJsonIsValid,
                                                    targetJsonRootType=targetJsonRootType,
                                                    targetJsonLength=targetJsonLength,
                                                    targetFilePath=targetFilePath,
                                                    targetFileName=targetFileName,
                                                    targetFileSize=targetFileSize,
                                                    targetFileChecksum=targetFileChecksum,
                                                    targetId=targetId,
                                                    targetClassUuid=targetClassUuid,
                                                    targetClassName=targetClassName,
                                                    targetClassId=targetClassId,
                                                    targetClassCode=targetClassCode,
                                                    eventId=eventId,
                                                    eventType=eventType,
                                                    event=event,
                                                    subEvent=subEvent,
                                                    eventDatetime=eventDatetime,
                                                    eventCode=eventCode,
                                                    eventLevel=eventLevel,
                                                    processed=processed,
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

            if self.check_attribute_type_conformity(targetLogIsValid, bool):
                if self.check_attribute_type_conformity(targetLogEntryCount, int):
                    if self.check_attribute_type_conformity(targetLogDamagedLineCount, int):
                        self._targetLogIsValid = targetLogIsValid
                        self._targetLogEntryCount = targetLogEntryCount
                        self._targetLogDamagedLineCount = targetLogDamagedLineCount
                    else:
                        raise TypeError("targetLogDamagedLineCount must be int")
                else:
                    raise TypeError("targetLogEntryCount must be int")
            else:
                raise TypeError("targetLogIsValid must be bool")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    IncompatibleJsonLogFileComparison
        """
        self = False

        try:
            if IncompatibleJsonLogFileComparison.check_attribute_type_conformity(data, dict):
                try:
                    self = IncompatibleJsonLogFileComparison(
                        id=data["id"],
                        comparedId=data["comparedId"],
                        comparedClassUuid=data["comparedClassUuid"],
                        comparedClassName=data["comparedClassName"],
                        comparedClassId=data["comparedClassId"],
                        comparedClassCode=data["comparedClassCode"],
                        targetJsonIsValid=data["targetJsonIsValid"],
                        targetJsonRootType=data["targetJsonRootType"],
                        targetJsonLength=data["targetJsonLength"],
                        targetLogIsValid=data["targetLogIsValid"],
                        targetLogEntryCount=data["targetLogEntryCount"],
                        targetLogDamagedLineCount=data["targetLogDamagedLineCount"],
                        targetFilePath=data["targetFilePath"],
                        targetFileName=data["targetFileName"],
                        targetFileSize=data["targetFileSize"],
                        targetFileChecksum=data["targetFileChecksum"],
                        targetId=data["targetId"],
                        targetClassUuid=data["targetClassUuid"],
                        targetClassName=data["targetClassName"],
                        targetClassId=data["targetClassId"],
                        targetClassCode=data["targetClassCode"],
                        eventId=data["eventId"],
                        eventType=data["eventType"],
                        event=data["event"],
                        subEvent=data["subEvent"],
                        eventDatetime=datetime.fromisoformat(data["eventDatetimeIsoFormat"]),
                        eventCode=data["eventCode"],
                        eventLevel=data["eventLevel"],
                        processed=data["processed"],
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
                    IncompatibleJsonLogFileComparison
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = IncompatibleJsonLogFileComparison.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    IncompatibleJsonLogFileComparison
        """
        self = dictData = False

        try:
            if IncompatibleJsonLogFileComparison.check_attribute_type_conformity(data, bytes):
                self = IncompatibleJsonLogFileComparison.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if IncompatibleJsonFileComparison.check_attributes_conformity(self):
            if (self.check_targetLogIsValid_conformity() and self.check_targetLogEntryCount_conformity()
                    and self.check_targetLogDamagedLineCount_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetLogIsValid":
                        self.targetLogIsValid = updateData[key]
                        success = True

                    elif key == "targetLogEntryCount":
                        self.targetLogEntryCount = updateData[key]
                        success = True

                    elif key == "targetLogDamagedLineCount":
                        self.targetLogDamagedLineCount = updateData[key]
                        success = True

                    else:
                        pass

                if IncompatibleJsonFileComparison.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = IncompatibleJsonFileComparison.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetLogIsValid': self.targetLogIsValid,
                    'targetLogEntryCount': self.targetLogEntryCount,
                    'targetLogDamagedLineCount': self.targetLogDamagedLineCount
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetLogIsValid = data['targetLogIsValid']
                    self.targetLogEntryCount = data['targetLogEntryCount']
                    self.targetLogDamagedLineCount = data['targetLogDamagedLineCount']

                    if IncompatibleJsonFileComparison.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{IncompatibleJsonFileComparison.__str__(self)}\
                targetLogIsValid: {self.targetLogIsValid}\n\
                targetLogEntryCount: {self.targetLogEntryCount}\n\
                targetLogDamagedLineCount: {self.targetLogDamagedLineCount}\n")
        else:
            return NOT_CONFORM_TEXT