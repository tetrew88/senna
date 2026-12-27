"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileComparisonEvents.encryptedFileEqualityChecked import *
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileEqualityChecked import *
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileComparisonEvents.encryptedLogFileComparisonEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of encrypted log file equality checked event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an encrypted log file equality checked event"

class EncryptedLogFileEqualityChecked(EncryptedFileEqualityChecked, LogFileEqualityChecked, EncryptedLogFileComparisonEvent):
    """
        class contained all basic information/functionality of an encrypted log file equality checked event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ClassComparisonEvent
                FileEvent
                FileComparisonEvent
                FileEqualityChecked
                EncryptedFileEvent
                EncryptedFileComparisonEvent
                EncryptedFileEqualityChecked
                LogFileEvent
                LogFileComparisonEvent
                LogFileEqualityChecked
                EncryptedLogFileEvent
                EncryptedLogFileComparisonEvent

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

                targetEncryptedIsAnalyzed: bool
                targetEncryptedFormat: str
                targetEncryptedIsValid: bool

                targetLogIsValid: bool
                targetLogEntryCount: int
                targetLogDamagedLineCount: int

                isEqual: bool
                comparedId: int
                comparedClassUuid: str
                comparedClassName: str
                comparedClassId: int
                comparedClassCode: int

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

                event informations:
                    eventId: id of the event (int)
                    eventType: type of the event, by default its family (str)
                    event: short text of what happened, it is also the message of the exception (str)
                    subEvent: free text used for give more precision on the event (str)
                    eventDatetime: datetime of the event, in UTC (datetime) (readonly)
                    strEventDatetime: text in the local time of the computer (str) (readonly)
                    eventDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)
                    eventCode: code of the event, see the error code values of globalValues.py (int (0: no code))
                    eventLevel: level of the event (int (0: default, 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed, see treat and untreat (bool)

                target information:
                    targetId: id of the primary target encrypted log file compared (int)
                    targetClassUuid: uuid of the primary target encrypted log file compared (str)
                    targetClassName: class name of the primary target encrypted log file compared (str)
                    targetClassId: class id of the primary target encrypted log file compared (int)
                    targetClassCode: class code of the primary target encrypted log file compared (int)

                target file information:
                    targetFilePath: filePath of the target file (str)
                    targetFileName: fileName of the target file (str)
                    targetFileSize: fileSize of the target file (int(-1: file not found))
                    targetFileChecksum: fileChecksum of the target file (str)

                target encrypted information (never the content of the file, never the secret key):
                    targetEncryptedIsAnalyzed: encryptedIsAnalyzed of the target encrypted log file (bool)
                    targetEncryptedFormat: encryptedFormat of the target encrypted log file (str("": format not recognized))
                    targetEncryptedIsValid: encryptedIsValid of the target encrypted log file (bool)

                target log information (never the content of the entries):
                    targetLogIsValid: logIsValid of the target encrypted log file (bool)
                    targetLogEntryCount: logEntryCount of the target encrypted log file (int(-1: log not analyzed))
                    targetLogDamagedLineCount: logDamagedLineCount of the target encrypted log file (int(-1: log not analyzed))

                compared information:
                    comparedId: id of the second encrypted log file compared (int)
                    comparedClassUuid: uuid of the second encrypted log file compared (str)
                    comparedClassName: class name of the second encrypted log file compared (str)
                    comparedClassId: class id of the second encrypted log file compared (int)
                    comparedClassCode: class code of the second encrypted log file compared (int)

                equality information:
                    isEqual: allow to know if both instances were equal (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: EncryptedLogFileEqualityChecked)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: EncryptedLogFileEqualityChecked)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: EncryptedLogFileEqualityChecked)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                check equality methods:
                    check_equality: method used for check equality between two EncryptedLogFile instances and populate data, refuse other instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, isEqual: bool = True, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetEncryptedIsAnalyzed: bool = False, targetEncryptedFormat: str = "", targetEncryptedIsValid: bool = False, targetLogIsValid: bool = False, targetLogEntryCount: int = -1, targetLogDamagedLineCount: int = -1, targetFilePath: str = "", targetFileName: str = "", targetFileSize: int = -1, targetFileChecksum: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "encryptedLogFileComparisonEvent", event: str = "encrypted log file equality checked", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "EncryptedLogFileEqualityChecked", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EncryptedLogFileEqualityChecked", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            EncryptedFileEqualityChecked.__init__(self,
                                                  isEqual=isEqual,
                                                  comparedId=comparedId,
                                                  comparedClassUuid=comparedClassUuid,
                                                  comparedClassName=comparedClassName,
                                                  comparedClassId=comparedClassId,
                                                  comparedClassCode=comparedClassCode,
                                                  targetEncryptedIsAnalyzed=targetEncryptedIsAnalyzed,
                                                  targetEncryptedFormat=targetEncryptedFormat,
                                                  targetEncryptedIsValid=targetEncryptedIsValid,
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

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if EncryptedFileEqualityChecked.check_attributes_conformity(self):
            if (self.check_targetLogIsValid_conformity() and self.check_targetLogEntryCount_conformity()
                    and self.check_targetLogDamagedLineCount_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """check equality methods"""
    def check_equality(self, primaryInstance: EncryptedLogFile, comparedInstance: EncryptedLogFile):
        """
            method used for check equality between two EncryptedLogFile instances and populate data

                return:
                    bool
        """
        success = False

        if isinstance(primaryInstance, EncryptedLogFile) and isinstance(comparedInstance, EncryptedLogFile):
            if EncryptedFileEqualityChecked.check_equality(self, primaryInstance, comparedInstance):
                success = True

        return success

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

                # the mother updates its own attributes
                if EncryptedFileEqualityChecked.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = EncryptedFileEqualityChecked.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetLogIsValid': self.targetLogIsValid,
                    'targetLogEntryCount': self.targetLogEntryCount,
                    'targetLogDamagedLineCount': self.targetLogDamagedLineCount
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.targetLogIsValid = data['targetLogIsValid']
                    self.targetLogEntryCount = data['targetLogEntryCount']
                    self.targetLogDamagedLineCount = data['targetLogDamagedLineCount']

                    if EncryptedFileEqualityChecked.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{EncryptedFileEqualityChecked.__str__(self)}\
                targetLogIsValid: {self.targetLogIsValid}\n\
                targetLogEntryCount: {self.targetLogEntryCount}\n\
                targetLogDamagedLineCount: {self.targetLogDamagedLineCount}\n")
        else:
            return NOT_CONFORM_TEXT