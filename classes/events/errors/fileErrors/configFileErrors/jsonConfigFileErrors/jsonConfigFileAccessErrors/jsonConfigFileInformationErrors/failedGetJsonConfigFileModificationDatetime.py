"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileModificationDatetime import *
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileModificationDatetime import *
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.jsonConfigFileInformationError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of failed get json config file modification datetime error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a failed get json config file modification datetime error"

class FailedGetJsonConfigFileModificationDatetime(FailedGetJsonFileModificationDatetime, FailedGetConfigFileModificationDatetime, JsonConfigFileInformationError):
    """
        class contained all basic information/functinality of a failed get json config file modification datetime error:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassAccessEvent
                ClassAccessError
                FileEvent
                FileError
                FileAccessError
                FileInformationError
                FailedGetFileModificationDatetime
                JsonFileEvent
                JsonFileError
                JsonFileAccessError
                JsonFileInformationError
                FailedGetJsonFileModificationDatetime
                ConfigFileEvent
                ConfigFileError
                ConfigFileAccessError
                ConfigFileInformationError
                FailedGetConfigFileModificationDatetime
                JsonConfigFileEvent
                JsonConfigFileError
                JsonConfigFileAccessError
                JsonConfigFileInformationError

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

                targetConfigIsValid: bool
                targetConfigFormat: str
                targetConfigIsComplete: bool

                accessorName: str
                accessType: str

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
                    targetId: id of the target json config file whose fileModificationDatetime search failed (int)
                    targetClassUuid: uuid of the json config file whose fileModificationDatetime search failed (str)
                    targetClassName: class name of the json config file whose fileModificationDatetime search failed (str)
                    targetClassId: class id of the json config file whose fileModificationDatetime search failed (int)
                    targetClassCode: class code of the json config file whose fileModificationDatetime search failed (int)

                target file information:
                    targetFilePath: filePath of the target file (str)
                    targetFileName: fileName of the target file (str)
                    targetFileSize: fileSize of the target file (int(-1: file not found))
                    targetFileChecksum: fileChecksum of the target file (str)

                target json information (never the values of the json):
                    targetJsonIsValid: jsonIsValid of the target json config file (bool)
                    targetJsonRootType: jsonRootType of the target json config file (str("": json not valid))
                    targetJsonLength: jsonLength of the target json config file (int(-1: root is not an object or an array))

                target config information (never the values of the config):
                    targetConfigIsValid: configIsValid of the target json config file (bool)
                    targetConfigFormat: configFormat of the target json config file (str: json)
                    targetConfigIsComplete: configIsComplete of the target json config file (bool)

                access information:
                    accessorName: name or identifier of the entity attempting the search (str)
                    accessType: type of access attempted (str: get)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: FailedGetJsonConfigFileModificationDatetime)
                    __init_from_json__: method used for initialize the class from json value (return: FailedGetJsonConfigFileModificationDatetime)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: FailedGetJsonConfigFileModificationDatetime)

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

    def __init__(self, accessorName: str = "", accessType: str = "get", targetJsonIsValid: bool = False, targetJsonRootType: str = "", targetJsonLength: int = -1, targetConfigIsValid: bool = False, targetConfigFormat: str = "", targetConfigIsComplete: bool = False, targetFilePath: str = "", targetFileName: str = "", targetFileSize: int = -1, targetFileChecksum: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "jsonConfigFileInformationError", event: str = "failed get json config file modification datetime", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_FAILURE, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "FailedGetJsonConfigFileModificationDatetime", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "FailedGetJsonConfigFileModificationDatetime", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            FailedGetJsonFileModificationDatetime.__init__(self,
                                                           accessorName=accessorName,
                                                           accessType=accessType,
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

            if self.check_attribute_type_conformity(targetConfigIsValid, bool):
                if self.check_attribute_type_conformity(targetConfigFormat, str):
                    if self.check_attribute_type_conformity(targetConfigIsComplete, bool):
                        self._targetConfigIsValid = targetConfigIsValid
                        self._targetConfigFormat = targetConfigFormat
                        self._targetConfigIsComplete = targetConfigIsComplete
                    else:
                        raise TypeError("targetConfigIsComplete must be bool")
                else:
                    raise TypeError("targetConfigFormat must be str")
            else:
                raise TypeError("targetConfigIsValid must be bool")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    FailedGetJsonConfigFileModificationDatetime
        """
        self = False

        try:
            if FailedGetJsonConfigFileModificationDatetime.check_attribute_type_conformity(data, dict):
                try:
                    self = FailedGetJsonConfigFileModificationDatetime(
                        id=data["id"],
                        accessorName=data["accessorName"],
                        accessType=data["accessType"],
                        targetJsonIsValid=data["targetJsonIsValid"],
                        targetJsonRootType=data["targetJsonRootType"],
                        targetJsonLength=data["targetJsonLength"],
                        targetConfigIsValid=data["targetConfigIsValid"],
                        targetConfigFormat=data["targetConfigFormat"],
                        targetConfigIsComplete=data["targetConfigIsComplete"],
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
                    FailedGetJsonConfigFileModificationDatetime
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = FailedGetJsonConfigFileModificationDatetime.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    FailedGetJsonConfigFileModificationDatetime
        """
        self = dictData = False

        try:
            if FailedGetJsonConfigFileModificationDatetime.check_attribute_type_conformity(data, bytes):
                self = FailedGetJsonConfigFileModificationDatetime.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if FailedGetJsonFileModificationDatetime.check_attributes_conformity(self):
            if (self.check_targetConfigIsValid_conformity() and self.check_targetConfigFormat_conformity()
                    and self.check_targetConfigIsComplete_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetConfigIsValid":
                        self.targetConfigIsValid = updateData[key]
                        success = True

                    elif key == "targetConfigFormat":
                        self.targetConfigFormat = updateData[key]
                        success = True

                    elif key == "targetConfigIsComplete":
                        self.targetConfigIsComplete = updateData[key]
                        success = True

                    else:
                        pass

                if FailedGetJsonFileModificationDatetime.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = FailedGetJsonFileModificationDatetime.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetConfigIsValid': self.targetConfigIsValid,
                    'targetConfigFormat': self.targetConfigFormat,
                    'targetConfigIsComplete': self.targetConfigIsComplete
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetConfigIsValid = data['targetConfigIsValid']
                    self.targetConfigFormat = data['targetConfigFormat']
                    self.targetConfigIsComplete = data['targetConfigIsComplete']

                    if FailedGetJsonFileModificationDatetime.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{FailedGetJsonFileModificationDatetime.__str__(self)}\
                targetConfigIsValid: {self.targetConfigIsValid}\n\
                targetConfigFormat: {self.targetConfigFormat}\n\
                targetConfigIsComplete: {self.targetConfigIsComplete}\n")
        else:
            return NOT_CONFORM_TEXT