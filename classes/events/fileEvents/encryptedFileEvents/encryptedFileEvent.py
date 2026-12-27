"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.fileEvents.fileEvent import *
from classes.utils.files.encryptedFile import *

"""basic values"""
BASIC_DESCRIPTION = "instance of encrypted file event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all encrypted file event of the core"

class EncryptedFileEvent(FileEvent):
    """
        class contained all basic information/functionality of all encrypted file event of the core:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                FileEvent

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
                    targetId: id of the encrypted file instance (int)
                    targetClassUuid: uuid of the encrypted file instance (str)
                    targetClassName: class name of the encrypted file instance (str)
                    targetClassId: class id of the encrypted file instance (int)
                    targetClassCode: class code of the encrypted file instance (int)

                target file information:
                    targetFilePath: filePath of the target file (str)
                    targetFileName: fileName of the target file (str)
                    targetFileSize: fileSize of the target file (int(-1: file not found))
                    targetFileChecksum: fileChecksum of the target file (str)

                target encrypted information (never the content of the file, never the secret key):
                    targetEncryptedIsAnalyzed: encryptedIsAnalyzed of the target encrypted file (bool)
                    targetEncryptedFormat: encryptedFormat of the target encrypted file (str("": format not recognized))
                    targetEncryptedIsValid: encryptedIsValid of the target encrypted file (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: EncryptedFileEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: EncryptedFileEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: EncryptedFileEvent)

                check methods:
                    check_targetEncryptedIsAnalyzed_conformity: method used for check the conformity of the targetEncryptedIsAnalyzed attribute (return: bool)
                    check_targetEncryptedFormat_conformity: method used for check the conformity of the targetEncryptedFormat attribute (return: bool)
                    check_targetEncryptedIsValid_conformity: method used for check the conformity of the targetEncryptedIsValid attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_file: method used for set target class, file and encrypted information from an EncryptedFile instance, refuse other instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetEncryptedIsAnalyzed: bool = False, targetEncryptedFormat: str = "", targetEncryptedIsValid: bool = False, targetFilePath: str = "", targetFileName: str = "", targetFileSize: int = -1, targetFileChecksum: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "encryptedFileEvent", event: str = "encrypted file event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "EncryptedFileEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EncryptedFileEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            FileEvent.__init__(self,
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

            if self.check_attribute_type_conformity(targetEncryptedIsAnalyzed, bool):
                if self.check_attribute_type_conformity(targetEncryptedFormat, str):
                    if self.check_attribute_type_conformity(targetEncryptedIsValid, bool):
                        self._targetEncryptedIsAnalyzed = targetEncryptedIsAnalyzed
                        self._targetEncryptedFormat = targetEncryptedFormat
                        self._targetEncryptedIsValid = targetEncryptedIsValid
                    else:
                        raise TypeError("targetEncryptedIsValid must be bool")
                else:
                    raise TypeError("targetEncryptedFormat must be str")
            else:
                raise TypeError("targetEncryptedIsAnalyzed must be bool")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetEncryptedIsAnalyzed(self):
        return self._targetEncryptedIsAnalyzed

    @targetEncryptedIsAnalyzed.setter
    def targetEncryptedIsAnalyzed(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetEncryptedIsAnalyzed = value
                self.update_update_informations()
            else:
                raise TypeError("targetEncryptedIsAnalyzed must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetEncryptedFormat(self):
        return self._targetEncryptedFormat

    @targetEncryptedFormat.setter
    def targetEncryptedFormat(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetEncryptedFormat = value
                self.update_update_informations()
            else:
                raise TypeError("targetEncryptedFormat must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetEncryptedIsValid(self):
        return self._targetEncryptedIsValid

    @targetEncryptedIsValid.setter
    def targetEncryptedIsValid(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetEncryptedIsValid = value
                self.update_update_informations()
            else:
                raise TypeError("targetEncryptedIsValid must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetEncryptedIsAnalyzed_conformity(self):
        """
            method used for check the targetEncryptedIsAnalyzed attribute conformity

                return:
                    bool
        """
        targetEncryptedIsAnalyzedIsConform = False

        if self.check_attribute_type_conformity(self.targetEncryptedIsAnalyzed, bool):
            targetEncryptedIsAnalyzedIsConform = True

        return targetEncryptedIsAnalyzedIsConform

    def check_targetEncryptedFormat_conformity(self):
        """
            method used for check the targetEncryptedFormat attribute conformity

                return:
                    bool
        """
        targetEncryptedFormatIsConform = False

        if self.check_attribute_type_conformity(self.targetEncryptedFormat, str):
            targetEncryptedFormatIsConform = True

        return targetEncryptedFormatIsConform

    def check_targetEncryptedIsValid_conformity(self):
        """
            method used for check the targetEncryptedIsValid attribute conformity

                return:
                    bool
        """
        targetEncryptedIsValidIsConform = False

        if self.check_attribute_type_conformity(self.targetEncryptedIsValid, bool):
            targetEncryptedIsValidIsConform = True

        return targetEncryptedIsValidIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if FileEvent.check_attributes_conformity(self):
            if (self.check_targetEncryptedIsAnalyzed_conformity() and self.check_targetEncryptedFormat_conformity()
                    and self.check_targetEncryptedIsValid_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_file(self, targetFile: EncryptedFile):
        """
            method used for set target class, file and encrypted information from an EncryptedFile instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetFile, EncryptedFile):
                if FileEvent.set_target_from_file(self, targetFile):
                    self.targetEncryptedIsAnalyzed = targetFile.encryptedIsAnalyzed
                    self.targetEncryptedFormat = targetFile.encryptedFormat
                    self.targetEncryptedIsValid = targetFile.encryptedIsValid
                    success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetEncryptedIsAnalyzed":
                        self.targetEncryptedIsAnalyzed = updateData[key]
                        success = True

                    elif key == "targetEncryptedFormat":
                        self.targetEncryptedFormat = updateData[key]
                        success = True

                    elif key == "targetEncryptedIsValid":
                        self.targetEncryptedIsValid = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if FileEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = FileEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetEncryptedIsAnalyzed': self.targetEncryptedIsAnalyzed,
                    'targetEncryptedFormat': self.targetEncryptedFormat,
                    'targetEncryptedIsValid': self.targetEncryptedIsValid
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
                    self.targetEncryptedIsAnalyzed = data['targetEncryptedIsAnalyzed']
                    self.targetEncryptedFormat = data['targetEncryptedFormat']
                    self.targetEncryptedIsValid = data['targetEncryptedIsValid']

                    if FileEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{FileEvent.__str__(self)}\
                targetEncryptedIsAnalyzed: {self.targetEncryptedIsAnalyzed}\n\
                targetEncryptedFormat: {self.targetEncryptedFormat}\n\
                targetEncryptedIsValid: {self.targetEncryptedIsValid}\n")
        else:
            return NOT_CONFORM_TEXT