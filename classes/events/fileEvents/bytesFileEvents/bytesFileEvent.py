"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.fileEvents.fileEvent import *
from classes.utils.files.bytesFile import *

"""basic values"""
BASIC_DESCRIPTION = "instance of bytes file event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all bytes file event of the core"

class BytesFileEvent(FileEvent):
    """
        class contained all basic information/functinality of all bytes file event of the core:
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
                    targetId: id of the bytes file instance (int)
                    targetClassUuid: uuid of the bytes file instance (str)
                    targetClassName: class name of the bytes file instance (str)
                    targetClassId: class id of the bytes file instance (int)
                    targetClassCode: class code of the bytes file instance (int)

                target file information:
                    targetFilePath: filePath of the target file (str)
                    targetFileName: fileName of the target file (str)
                    targetFileSize: fileSize of the target file (int(-1: file not found))
                    targetFileChecksum: fileChecksum of the target file (str)

                target bytes information (never the bytes of the file):
                    targetBytesIsAnalyzed: bytesIsAnalyzed of the target bytes file (bool)
                    targetBytesFormat: bytesFormat of the target bytes file (str("": format not recognized))
                    targetBytesIsBinary: bytesIsBinary of the target bytes file (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: BytesFileEvent)
                    __init_from_json__: method used for initialize the class from json value (return: BytesFileEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: BytesFileEvent)

                check methods:
                    check_targetBytesIsAnalyzed_conformity: method used for check the conformity of the targetBytesIsAnalyzed attribute (return: bool)
                    check_targetBytesFormat_conformity: method used for check the conformity of the targetBytesFormat attribute (return: bool)
                    check_targetBytesIsBinary_conformity: method used for check the conformity of the targetBytesIsBinary attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_file: method used for set target class, file and bytes information from a BytesFile instance, refuse other instance (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, targetBytesIsAnalyzed: bool = False, targetBytesFormat: str = "", targetBytesIsBinary: bool = False, targetFilePath: str = "", targetFileName: str = "", targetFileSize: int = -1, targetFileChecksum: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "bytesFileEvent", event: str = "bytes file event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "BytesFileEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BytesFileEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetBytesIsAnalyzed, bool):
                if self.check_attribute_type_conformity(targetBytesFormat, str):
                    if self.check_attribute_type_conformity(targetBytesIsBinary, bool):
                        self._targetBytesIsAnalyzed = targetBytesIsAnalyzed
                        self._targetBytesFormat = targetBytesFormat
                        self._targetBytesIsBinary = targetBytesIsBinary
                    else:
                        raise TypeError("targetBytesIsBinary must be bool")
                else:
                    raise TypeError("targetBytesFormat must be str")
            else:
                raise TypeError("targetBytesIsAnalyzed must be bool")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    BytesFileEvent
        """
        self = False

        try:
            if BytesFileEvent.check_attribute_type_conformity(data, dict):
                try:
                    self = BytesFileEvent(
                        id=data["id"],
                        targetBytesIsAnalyzed=data["targetBytesIsAnalyzed"],
                        targetBytesFormat=data["targetBytesFormat"],
                        targetBytesIsBinary=data["targetBytesIsBinary"],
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
                    BytesFileEvent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = BytesFileEvent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    BytesFileEvent
        """
        self = dictData = False

        try:
            if BytesFileEvent.check_attribute_type_conformity(data, bytes):
                self = BytesFileEvent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def targetBytesIsAnalyzed(self):
        return self._targetBytesIsAnalyzed

    @targetBytesIsAnalyzed.setter
    def targetBytesIsAnalyzed(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetBytesIsAnalyzed = value
                self.update_update_informations()
            else:
                raise TypeError("targetBytesIsAnalyzed must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetBytesFormat(self):
        return self._targetBytesFormat

    @targetBytesFormat.setter
    def targetBytesFormat(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetBytesFormat = value
                self.update_update_informations()
            else:
                raise TypeError("targetBytesFormat must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetBytesIsBinary(self):
        return self._targetBytesIsBinary

    @targetBytesIsBinary.setter
    def targetBytesIsBinary(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetBytesIsBinary = value
                self.update_update_informations()
            else:
                raise TypeError("targetBytesIsBinary must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetBytesIsAnalyzed_conformity(self):
        targetBytesIsAnalyzedIsConform = False

        if self.check_attribute_type_conformity(self.targetBytesIsAnalyzed, bool):
            targetBytesIsAnalyzedIsConform = True

        return targetBytesIsAnalyzedIsConform

    def check_targetBytesFormat_conformity(self):
        targetBytesFormatIsConform = False

        if self.check_attribute_type_conformity(self.targetBytesFormat, str):
            targetBytesFormatIsConform = True

        return targetBytesFormatIsConform

    def check_targetBytesIsBinary_conformity(self):
        targetBytesIsBinaryIsConform = False

        if self.check_attribute_type_conformity(self.targetBytesIsBinary, bool):
            targetBytesIsBinaryIsConform = True

        return targetBytesIsBinaryIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if FileEvent.check_attributes_conformity(self):
            if (self.check_targetBytesIsAnalyzed_conformity() and self.check_targetBytesFormat_conformity()
                    and self.check_targetBytesIsBinary_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_file(self, targetFile: BytesFile):
        """
            method used for set target class, file and bytes information from a BytesFile instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetFile, BytesFile):
                if FileEvent.set_target_from_file(self, targetFile):
                    self.targetBytesIsAnalyzed = targetFile.bytesIsAnalyzed
                    self.targetBytesFormat = targetFile.bytesFormat
                    self.targetBytesIsBinary = targetFile.bytesIsBinary
                    success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetBytesIsAnalyzed":
                        self.targetBytesIsAnalyzed = updateData[key]
                        success = True

                    elif key == "targetBytesFormat":
                        self.targetBytesFormat = updateData[key]
                        success = True

                    elif key == "targetBytesIsBinary":
                        self.targetBytesIsBinary = updateData[key]
                        success = True

                    else:
                        pass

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
                    'targetBytesIsAnalyzed': self.targetBytesIsAnalyzed,
                    'targetBytesFormat': self.targetBytesFormat,
                    'targetBytesIsBinary': self.targetBytesIsBinary
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetBytesIsAnalyzed = data['targetBytesIsAnalyzed']
                    self.targetBytesFormat = data['targetBytesFormat']
                    self.targetBytesIsBinary = data['targetBytesIsBinary']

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
                targetBytesIsAnalyzed: {self.targetBytesIsAnalyzed}\n\
                targetBytesFormat: {self.targetBytesFormat}\n\
                targetBytesIsBinary: {self.targetBytesIsBinary}\n")
        else:
            return NOT_CONFORM_TEXT