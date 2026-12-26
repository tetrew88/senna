"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.invalidBytesFileChecksum import *
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.invalidConfigFileChecksum import *
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileAccessError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of invalid bytes config file checksum error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a invalid bytes config file checksum error"

class InvalidBytesConfigFileChecksum(InvalidBytesFileChecksum, InvalidConfigFileChecksum, BytesConfigFileAccessError):
    """
        class contained all basic information/functinality of a invalid bytes config file checksum error:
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
                InvalidFileChecksum
                BytesFileEvent
                BytesFileError
                BytesFileAccessError
                InvalidBytesFileChecksum
                ConfigFileEvent
                ConfigFileError
                ConfigFileAccessError
                InvalidConfigFileChecksum
                BytesConfigFileEvent
                BytesConfigFileError
                BytesConfigFileAccessError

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

                targetBytesIsAnalyzed: bool
                targetBytesFormat: str
                targetBytesIsBinary: bool

                targetConfigIsValid: bool
                targetConfigFormat: str
                targetConfigIsComplete: bool

                expectedChecksum: str
                actualChecksum: str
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
                    targetId: id of the target bytes config file whose checksum is invalid (int)
                    targetClassUuid: uuid of the bytes config file whose checksum is invalid (str)
                    targetClassName: class name of the bytes config file whose checksum is invalid (str)
                    targetClassId: class id of the bytes config file whose checksum is invalid (int)
                    targetClassCode: class code of the bytes config file whose checksum is invalid (int)

                target file information:
                    targetFilePath: filePath of the target file (str)
                    targetFileName: fileName of the target file (str)
                    targetFileSize: fileSize of the target file (int(-1: file not found))
                    targetFileChecksum: fileChecksum of the target file (str)

                target bytes information (never the bytes of the file):
                    targetBytesIsAnalyzed: bytesIsAnalyzed of the target bytes config file (bool)
                    targetBytesFormat: bytesFormat of the target bytes config file (str("": format not recognized))
                    targetBytesIsBinary: bytesIsBinary of the target bytes config file (bool)

                target config information (never the values of the config):
                    targetConfigIsValid: configIsValid of the target bytes config file (bool)
                    targetConfigFormat: configFormat of the target bytes config file (str: bytes)
                    targetConfigIsComplete: configIsComplete of the target bytes config file (bool)

                access & checksum information:
                    accessorName: name or identifier of the entity verifying the checksum (str)
                    accessType: type of access performed (str: verify)
                    expectedChecksum: expected SHA-256 checksum value (str)
                    actualChecksum: actual computed SHA-256 checksum value of the target instance (str)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: InvalidBytesConfigFileChecksum)
                    __init_from_json__: method used for initialize the class from json value (return: InvalidBytesConfigFileChecksum)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: InvalidBytesConfigFileChecksum)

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

    def __init__(self, expectedChecksum: str = "", actualChecksum: str = "", accessorName: str = "", accessType: str = "verify", targetBytesIsAnalyzed: bool = False, targetBytesFormat: str = "", targetBytesIsBinary: bool = False, targetConfigIsValid: bool = False, targetConfigFormat: str = "", targetConfigIsComplete: bool = False, targetFilePath: str = "", targetFileName: str = "", targetFileSize: int = -1, targetFileChecksum: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "bytesConfigFileAccessError", event: str = "invalid bytes config file checksum", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_NOT_CONFORM, eventLevel: int = LEVEL_HIGH, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "InvalidBytesConfigFileChecksum", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "InvalidBytesConfigFileChecksum", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            InvalidBytesFileChecksum.__init__(self,
                                              expectedChecksum=expectedChecksum,
                                              actualChecksum=actualChecksum,
                                              accessorName=accessorName,
                                              accessType=accessType,
                                              targetBytesIsAnalyzed=targetBytesIsAnalyzed,
                                              targetBytesFormat=targetBytesFormat,
                                              targetBytesIsBinary=targetBytesIsBinary,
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
                    InvalidBytesConfigFileChecksum
        """
        self = False

        try:
            if InvalidBytesConfigFileChecksum.check_attribute_type_conformity(data, dict):
                try:
                    self = InvalidBytesConfigFileChecksum(
                        id=data["id"],
                        expectedChecksum=data["expectedChecksum"],
                        actualChecksum=data["actualChecksum"],
                        accessorName=data["accessorName"],
                        accessType=data["accessType"],
                        targetBytesIsAnalyzed=data["targetBytesIsAnalyzed"],
                        targetBytesFormat=data["targetBytesFormat"],
                        targetBytesIsBinary=data["targetBytesIsBinary"],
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
                    InvalidBytesConfigFileChecksum
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = InvalidBytesConfigFileChecksum.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    InvalidBytesConfigFileChecksum
        """
        self = dictData = False

        try:
            if InvalidBytesConfigFileChecksum.check_attribute_type_conformity(data, bytes):
                self = InvalidBytesConfigFileChecksum.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if InvalidBytesFileChecksum.check_attributes_conformity(self):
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

                if InvalidBytesFileChecksum.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = InvalidBytesFileChecksum.to_dict(self, excludeChecksum)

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

                    if InvalidBytesFileChecksum.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{InvalidBytesFileChecksum.__str__(self)}\
                targetConfigIsValid: {self.targetConfigIsValid}\n\
                targetConfigFormat: {self.targetConfigFormat}\n\
                targetConfigIsComplete: {self.targetConfigIsComplete}\n")
        else:
            return NOT_CONFORM_TEXT