"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.utils.files.file import *

"""basic values"""
BASIC_DESCRIPTION = "instance of file event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all file event of the core"

class FileEvent(ClassEvent):
    """
        class contained all basic information/functinality of all file event of the core:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent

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
                    targetId: id of the target file instance (int)
                    targetClassUuid: uuid of the target file instance (str)
                    targetClassName: class name of the target file instance (str)
                    targetClassId: class id of the target file instance (int)
                    targetClassCode: class code of the target file instance (int)

                target file information:
                    targetFilePath: filePath of the target file (str)
                    targetFileName: fileName of the target file (str)
                    targetFileSize: fileSize of the target file (int(-1: file not found))
                    targetFileChecksum: fileChecksum of the target file (str)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: FileEvent)
                    __init_from_json__: method used for initialize the class from json value (return: FileEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: FileEvent)

                check methods:
                    check_targetFilePath_conformity: method used for check the conformity of the targetFilePath attribute (return: bool)
                    check_targetFileName_conformity: method used for check the conformity of the targetFileName attribute (return: bool)
                    check_targetFileSize_conformity: method used for check the conformity of the targetFileSize attribute (return: bool)
                    check_targetFileChecksum_conformity: method used for check the conformity of the targetFileChecksum attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and file information from a File instance, refuse other instance (return: bool)
                    set_target_from_file: method used for set target class and file information from a File instance (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, targetFilePath: str = "", targetFileName: str = "", targetFileSize: int = -1, targetFileChecksum: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "fileEvent", event: str = "file event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "FileEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "FileEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ClassEvent.__init__(self,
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

            if self.check_attribute_type_conformity(targetFileSize, int):
                if self.check_attribute_type_conformity(targetFilePath, str):
                    if self.check_attribute_type_conformity(targetFileName, str):
                        if self.check_attribute_type_conformity(targetFileChecksum, str):
                            self._targetFilePath = targetFilePath
                            self._targetFileName = targetFileName
                            self._targetFileSize = targetFileSize
                            self._targetFileChecksum = targetFileChecksum
                        else:
                            raise TypeError("targetFileChecksum must be str")
                    else:
                        raise TypeError("targetFileName must be str")
                else:
                    raise TypeError("targetFilePath must be str")
            else:
                raise TypeError("targetFileSize must be int")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    FileEvent
        """
        self = False

        try:
            if FileEvent.check_attribute_type_conformity(data, dict):
                try:
                    self = FileEvent(
                        id=data["id"],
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
                    FileEvent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = FileEvent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    FileEvent
        """
        self = dictData = False

        try:
            if FileEvent.check_attribute_type_conformity(data, bytes):
                self = FileEvent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def targetFileSize(self):
        return self._targetFileSize

    @targetFileSize.setter
    def targetFileSize(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetFileSize = value
                self.update_update_informations()
            else:
                raise TypeError("targetFileSize must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetFilePath(self):
        return self._targetFilePath

    @targetFilePath.setter
    def targetFilePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetFilePath = value
                self.update_update_informations()
            else:
                raise TypeError("targetFilePath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetFileName(self):
        return self._targetFileName

    @targetFileName.setter
    def targetFileName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetFileName = value
                self.update_update_informations()
            else:
                raise TypeError("targetFileName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetFileChecksum(self):
        return self._targetFileChecksum

    @targetFileChecksum.setter
    def targetFileChecksum(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetFileChecksum = value
                self.update_update_informations()
            else:
                raise TypeError("targetFileChecksum must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetFileSize_conformity(self):
        targetFileSizeIsConform = False

        if self.check_attribute_type_conformity(self.targetFileSize, int):
            targetFileSizeIsConform = True

        return targetFileSizeIsConform

    def check_targetFilePath_conformity(self):
        targetFilePathIsConform = False

        if self.check_attribute_type_conformity(self.targetFilePath, str):
            targetFilePathIsConform = True

        return targetFilePathIsConform

    def check_targetFileName_conformity(self):
        targetFileNameIsConform = False

        if self.check_attribute_type_conformity(self.targetFileName, str):
            targetFileNameIsConform = True

        return targetFileNameIsConform

    def check_targetFileChecksum_conformity(self):
        targetFileChecksumIsConform = False

        if self.check_attribute_type_conformity(self.targetFileChecksum, str):
            targetFileChecksumIsConform = True

        return targetFileChecksumIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetFileSize_conformity() and self.check_targetFilePath_conformity()
                    and self.check_targetFileName_conformity() and self.check_targetFileChecksum_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: File):
        """
            method used for set target class and file information from a File instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, File):
                if self.set_target_from_file(instance):
                    success = True

        return success

    def set_target_from_file(self, targetFile: File):
        """
            method used for set target class and file information from a File instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetFile, File):
                if targetFile.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetFile):
                        self.targetFilePath = targetFile.filePath
                        self.targetFileName = targetFile.fileName
                        self.targetFileSize = targetFile.fileSize
                        self.targetFileChecksum = targetFile.fileChecksum
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetFileSize":
                        self.targetFileSize = updateData[key]
                        success = True

                    elif key == "targetFilePath":
                        self.targetFilePath = updateData[key]
                        success = True

                    elif key == "targetFileName":
                        self.targetFileName = updateData[key]
                        success = True

                    elif key == "targetFileChecksum":
                        self.targetFileChecksum = updateData[key]
                        success = True

                    else:
                        pass

                if ClassEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = ClassEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetFilePath': self.targetFilePath,
                    'targetFileName': self.targetFileName,
                    'targetFileSize': self.targetFileSize,
                    'targetFileChecksum': self.targetFileChecksum
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetFilePath = data['targetFilePath']
                    self.targetFileName = data['targetFileName']
                    self.targetFileSize = data['targetFileSize']
                    self.targetFileChecksum = data['targetFileChecksum']

                    if ClassEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{ClassEvent.__str__(self)}\
                targetFilePath: {self.targetFilePath}\n\
                targetFileName: {self.targetFileName}\n\
                targetFileSize: {self.targetFileSize}\n\
                targetFileChecksum: {self.targetFileChecksum}\n")
        else:
            return NOT_CONFORM_TEXT