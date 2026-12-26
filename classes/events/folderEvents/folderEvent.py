"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.utils.folders.folder import *

"""basic values"""
BASIC_DESCRIPTION = "instance of folder event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all folder event of the core"

class FolderEvent(ClassEvent):
    """
        class contained all basic information/functinality of all folder event of the core:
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

                targetFolderPath: str
                targetFolderName: str
                targetFolderSize: int
                targetFolderFileCount: int
                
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
                    targetId: id of the target folder instance (int)
                    targetClassUuid: uuid of the target folder instance (str)
                    targetClassName: class name of the target folder instance (str)
                    targetClassId: class id of the target folder instance (int)
                    targetClassCode: class code of the target folder instance (int)

                target folder information:
                    targetFolderPath: folderPath of the target folder (str)
                    targetFolderName: folderName of the target folder (str)
                    targetFolderSize: folderSize of the target folder (int(-1: content of the folder not analyzed))
                    targetFolderFileCount: folderFileCount of the target folder (int(-1: content of the folder not analyzed))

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
                    __init_from_dict__: method used for initialize the class from a dict (return: FolderEvent)
                    __init_from_json__: method used for initialize the class from json value (return: FolderEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: FolderEvent)

                check methods:
                    check_targetFolderPath_conformity: method used for check the conformity of the targetFolderPath attribute (return: bool)
                    check_targetFolderName_conformity: method used for check the conformity of the targetFolderName attribute (return: bool)
                    check_targetFolderSize_conformity: method used for check the conformity of the targetFolderSize attribute (return: bool)
                    check_targetFolderFileCount_conformity: method used for check the conformity of the targetFolderFileCount attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and folder information from a Folder instance, refuse other instance (return: bool)
                    set_target_from_folder: method used for set target class and folder information from a Folder instance (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, targetFolderPath: str = "", targetFolderName: str = "", targetFolderSize: int = -1, targetFolderFileCount: int = -1, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "folderEvent", event: str = "folder event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "FolderEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "FolderEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetFolderSize, int):
                if self.check_attribute_type_conformity(targetFolderPath, str):
                    if self.check_attribute_type_conformity(targetFolderName, str):
                        if self.check_attribute_type_conformity(targetFolderFileCount, int):
                            self._targetFolderPath = targetFolderPath
                            self._targetFolderName = targetFolderName
                            self._targetFolderSize = targetFolderSize
                            self._targetFolderFileCount = targetFolderFileCount
                        else:
                            raise TypeError("targetFolderFileCount must be int")
                    else:
                        raise TypeError("targetFolderName must be str")
                else:
                    raise TypeError("targetFolderPath must be str")
            else:
                raise TypeError("targetFolderSize must be int")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    FolderEvent
        """
        self = False

        try:
            if FolderEvent.check_attribute_type_conformity(data, dict):
                try:
                    self = FolderEvent(
                        id=data["id"],
                        targetFolderPath=data["targetFolderPath"],
                        targetFolderName=data["targetFolderName"],
                        targetFolderSize=data["targetFolderSize"],
                        targetFolderFileCount=data["targetFolderFileCount"],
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
                    FolderEvent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = FolderEvent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    FolderEvent
        """
        self = dictData = False

        try:
            if FolderEvent.check_attribute_type_conformity(data, bytes):
                self = FolderEvent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def targetFolderSize(self):
        return self._targetFolderSize

    @targetFolderSize.setter
    def targetFolderSize(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetFolderSize = value
                self.update_update_informations()
            else:
                raise TypeError("targetFolderSize must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetFolderPath(self):
        return self._targetFolderPath

    @targetFolderPath.setter
    def targetFolderPath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetFolderPath = value
                self.update_update_informations()
            else:
                raise TypeError("targetFolderPath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetFolderName(self):
        return self._targetFolderName

    @targetFolderName.setter
    def targetFolderName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetFolderName = value
                self.update_update_informations()
            else:
                raise TypeError("targetFolderName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetFolderFileCount(self):
        return self._targetFolderFileCount

    @targetFolderFileCount.setter
    def targetFolderFileCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetFolderFileCount = value
                self.update_update_informations()
            else:
                raise TypeError("targetFolderFileCount must be int")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetFolderSize_conformity(self):
        targetFolderSizeIsConform = False

        if self.check_attribute_type_conformity(self.targetFolderSize, int):
            targetFolderSizeIsConform = True

        return targetFolderSizeIsConform

    def check_targetFolderPath_conformity(self):
        targetFolderPathIsConform = False

        if self.check_attribute_type_conformity(self.targetFolderPath, str):
            targetFolderPathIsConform = True

        return targetFolderPathIsConform

    def check_targetFolderName_conformity(self):
        targetFolderNameIsConform = False

        if self.check_attribute_type_conformity(self.targetFolderName, str):
            targetFolderNameIsConform = True

        return targetFolderNameIsConform

    def check_targetFolderFileCount_conformity(self):
        targetFolderFileCountIsConform = False

        if self.check_attribute_type_conformity(self.targetFolderFileCount, int):
            targetFolderFileCountIsConform = True

        return targetFolderFileCountIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetFolderSize_conformity() and self.check_targetFolderPath_conformity()
                    and self.check_targetFolderName_conformity() and self.check_targetFolderFileCount_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: Folder):
        """
            method used for set target class and folder information from a Folder instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Folder):
                if self.set_target_from_folder(instance):
                    success = True

        return success

    def set_target_from_folder(self, targetFolder: Folder):
        """
            method used for set target class and folder information from a Folder instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetFolder, Folder):
                if targetFolder.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetFolder):
                        self.targetFolderPath = targetFolder.folderPath
                        self.targetFolderName = targetFolder.folderName
                        self.targetFolderSize = targetFolder.folderSize
                        self.targetFolderFileCount = targetFolder.folderFileCount
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetFolderSize":
                        self.targetFolderSize = updateData[key]
                        success = True

                    elif key == "targetFolderPath":
                        self.targetFolderPath = updateData[key]
                        success = True

                    elif key == "targetFolderName":
                        self.targetFolderName = updateData[key]
                        success = True

                    elif key == "targetFolderFileCount":
                        self.targetFolderFileCount = updateData[key]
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
                    'targetFolderPath': self.targetFolderPath,
                    'targetFolderName': self.targetFolderName,
                    'targetFolderSize': self.targetFolderSize,
                    'targetFolderFileCount': self.targetFolderFileCount
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetFolderPath = data['targetFolderPath']
                    self.targetFolderName = data['targetFolderName']
                    self.targetFolderSize = data['targetFolderSize']
                    self.targetFolderFileCount = data['targetFolderFileCount']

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
                targetFolderPath: {self.targetFolderPath}\n\
                targetFolderName: {self.targetFolderName}\n\
                targetFolderSize: {self.targetFolderSize}\n\
                targetFolderFileCount: {self.targetFolderFileCount}\n")
        else:
            return NOT_CONFORM_TEXT