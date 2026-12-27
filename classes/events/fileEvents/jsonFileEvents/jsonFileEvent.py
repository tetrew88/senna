"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.fileEvents.fileEvent import *
from classes.utils.files.jsonFile import *

"""basic values"""
BASIC_DESCRIPTION = "instance of json file event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all json file event of the core"

class JsonFileEvent(FileEvent):
    """
        class contained all basic information/functionality of all json file event of the core:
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

                targetJsonIsValid: bool
                targetJsonRootType: str
                targetJsonLength: int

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
                    targetId: id of the json file instance (int)
                    targetClassUuid: uuid of the json file instance (str)
                    targetClassName: class name of the json file instance (str)
                    targetClassId: class id of the json file instance (int)
                    targetClassCode: class code of the json file instance (int)

                target file information:
                    targetFilePath: filePath of the target file (str)
                    targetFileName: fileName of the target file (str)
                    targetFileSize: fileSize of the target file (int(-1: file not found))
                    targetFileChecksum: fileChecksum of the target file (str)

                target json information (never the values of the json):
                    targetJsonIsValid: jsonIsValid of the target json file (bool)
                    targetJsonRootType: jsonRootType of the target json file (str("": json not valid))
                    targetJsonLength: jsonLength of the target json file (int(-1: root is not an object or an array))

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: JsonFileEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: JsonFileEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: JsonFileEvent)

                check methods:
                    check_targetJsonIsValid_conformity: method used for check the conformity of the targetJsonIsValid attribute (return: bool)
                    check_targetJsonRootType_conformity: method used for check the conformity of the targetJsonRootType attribute (return: bool)
                    check_targetJsonLength_conformity: method used for check the conformity of the targetJsonLength attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_file: method used for set target class, file and json information from a JsonFile instance, refuse other instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetJsonIsValid: bool = False, targetJsonRootType: str = "", targetJsonLength: int = -1, targetFilePath: str = "", targetFileName: str = "", targetFileSize: int = -1, targetFileChecksum: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "jsonFileEvent", event: str = "json file event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "JsonFileEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "JsonFileEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetJsonIsValid, bool):
                if self.check_attribute_type_conformity(targetJsonRootType, str):
                    if self.check_attribute_type_conformity(targetJsonLength, int):
                        self._targetJsonIsValid = targetJsonIsValid
                        self._targetJsonRootType = targetJsonRootType
                        self._targetJsonLength = targetJsonLength
                    else:
                        raise TypeError("targetJsonLength must be int")
                else:
                    raise TypeError("targetJsonRootType must be str")
            else:
                raise TypeError("targetJsonIsValid must be bool")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetJsonIsValid(self):
        return self._targetJsonIsValid

    @targetJsonIsValid.setter
    def targetJsonIsValid(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetJsonIsValid = value
                self.update_update_informations()
            else:
                raise TypeError("targetJsonIsValid must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetJsonRootType(self):
        return self._targetJsonRootType

    @targetJsonRootType.setter
    def targetJsonRootType(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetJsonRootType = value
                self.update_update_informations()
            else:
                raise TypeError("targetJsonRootType must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetJsonLength(self):
        return self._targetJsonLength

    @targetJsonLength.setter
    def targetJsonLength(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetJsonLength = value
                self.update_update_informations()
            else:
                raise TypeError("targetJsonLength must be int")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetJsonIsValid_conformity(self):
        """
            method used for check the targetJsonIsValid attribute conformity

                return:
                    bool
        """
        targetJsonIsValidIsConform = False

        if self.check_attribute_type_conformity(self.targetJsonIsValid, bool):
            targetJsonIsValidIsConform = True

        return targetJsonIsValidIsConform

    def check_targetJsonRootType_conformity(self):
        """
            method used for check the targetJsonRootType attribute conformity

                return:
                    bool
        """
        targetJsonRootTypeIsConform = False

        if self.check_attribute_type_conformity(self.targetJsonRootType, str):
            targetJsonRootTypeIsConform = True

        return targetJsonRootTypeIsConform

    def check_targetJsonLength_conformity(self):
        """
            method used for check the targetJsonLength attribute conformity

                return:
                    bool
        """
        targetJsonLengthIsConform = False

        if self.check_attribute_type_conformity(self.targetJsonLength, int):
            targetJsonLengthIsConform = True

        return targetJsonLengthIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if FileEvent.check_attributes_conformity(self):
            if (self.check_targetJsonIsValid_conformity() and self.check_targetJsonRootType_conformity()
                    and self.check_targetJsonLength_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_file(self, targetFile: JsonFile):
        """
            method used for set target class, file and json information from a JsonFile instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetFile, JsonFile):
                if FileEvent.set_target_from_file(self, targetFile):
                    self.targetJsonIsValid = targetFile.jsonIsValid
                    self.targetJsonRootType = targetFile.jsonRootType
                    self.targetJsonLength = targetFile.jsonLength
                    success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetJsonIsValid":
                        self.targetJsonIsValid = updateData[key]
                        success = True

                    elif key == "targetJsonRootType":
                        self.targetJsonRootType = updateData[key]
                        success = True

                    elif key == "targetJsonLength":
                        self.targetJsonLength = updateData[key]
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
                    'targetJsonIsValid': self.targetJsonIsValid,
                    'targetJsonRootType': self.targetJsonRootType,
                    'targetJsonLength': self.targetJsonLength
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
                    self.targetJsonIsValid = data['targetJsonIsValid']
                    self.targetJsonRootType = data['targetJsonRootType']
                    self.targetJsonLength = data['targetJsonLength']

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
                targetJsonIsValid: {self.targetJsonIsValid}\n\
                targetJsonRootType: {self.targetJsonRootType}\n\
                targetJsonLength: {self.targetJsonLength}\n")
        else:
            return NOT_CONFORM_TEXT