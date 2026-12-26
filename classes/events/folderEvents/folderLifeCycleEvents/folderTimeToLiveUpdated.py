"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderLifeCycleEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of folder time to live updated event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a folder time to live updated event"

class FolderTimeToLiveUpdated(FolderLifeCycleEvent):
    """
        class contained all basic information/functinality of a folder time to live updated event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ClassLifeCycleEvent
                FolderEvent
                FolderLifeCycleEvent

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

                oldTimeToLive: int
                newTimeToLive: int
                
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
                    targetId: id of the target folder whose TTL was updated (int)
                    targetClassUuid: uuid of the folder whose TTL was updated (str)
                    targetClassName: class name of the folder whose TTL was updated (str)
                    targetClassId: class id of the folder whose TTL was updated (int)
                    targetClassCode: class code of the folder whose TTL was updated (int)
                    oldTimeToLive: previous timeToLive value of the target instance (int)
                    newTimeToLive: new timeToLive value of the target instance (int)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: FolderTimeToLiveUpdated)
                    __init_from_json__: method used for initialize the class from json value (return: FolderTimeToLiveUpdated)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: FolderTimeToLiveUpdated)

                check methods:
                    check_oldTimeToLive_conformity: method used for check the conformity of the oldTimeToLive attribute (return: bool)
                    check_newTimeToLive_conformity: method used for check the conformity of the newTimeToLive attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, oldTimeToLive: int = 0, newTimeToLive: int = 0, targetFolderPath: str = "", targetFolderName: str = "", targetFolderSize: int = -1, targetFolderFileCount: int = -1, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "folderLifeCycleEvent", event: str = "folder time to live updated", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "FolderTimeToLiveUpdated", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "FolderTimeToLiveUpdated", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            FolderLifeCycleEvent.__init__(self,
                                          targetFolderPath=targetFolderPath,
                                          targetFolderName=targetFolderName,
                                          targetFolderSize=targetFolderSize,
                                          targetFolderFileCount=targetFolderFileCount,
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

            if self.check_attribute_type_conformity(oldTimeToLive, int):
                if self.check_attribute_type_conformity(newTimeToLive, int):
                    self._oldTimeToLive = oldTimeToLive
                    self._newTimeToLive = newTimeToLive
                else:
                    raise TypeError("newTimeToLive must be int")
            else:
                raise TypeError("oldTimeToLive must be int")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    FolderTimeToLiveUpdated
        """
        self = False

        try:
            if FolderTimeToLiveUpdated.check_attribute_type_conformity(data, dict):
                try:
                    self = FolderTimeToLiveUpdated(
                        id=data["id"],
                        oldTimeToLive=data["oldTimeToLive"],
                        newTimeToLive=data["newTimeToLive"],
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
                    FolderTimeToLiveUpdated
        """
        self = dictData = False

        try:
            dictData = json.loads(data)
            self = FolderTimeToLiveUpdated.__init_from_dict__(dictData)
        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    FolderTimeToLiveUpdated
        """
        self = dictData = False

        try:
            if FolderTimeToLiveUpdated.check_attribute_type_conformity(data, bytes):
                self = FolderTimeToLiveUpdated.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")
        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def oldTimeToLive(self):
        return self._oldTimeToLive

    @oldTimeToLive.setter
    def oldTimeToLive(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._oldTimeToLive = value
                self.update_update_informations()
            else:
                raise TypeError("oldTimeToLive must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def newTimeToLive(self):
        return self._newTimeToLive

    @newTimeToLive.setter
    def newTimeToLive(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._newTimeToLive = value
                self.update_update_informations()
            else:
                raise TypeError("newTimeToLive must be int")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_oldTimeToLive_conformity(self):
        oldTimeToLiveIsConform = False

        if self.check_attribute_type_conformity(self.oldTimeToLive, int):
            oldTimeToLiveIsConform = True

        return oldTimeToLiveIsConform

    def check_newTimeToLive_conformity(self):
        newTimeToLiveIsConform = False

        if self.check_attribute_type_conformity(self.newTimeToLive, int):
            newTimeToLiveIsConform = True

        return newTimeToLiveIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if FolderLifeCycleEvent.check_attributes_conformity(self):
            if self.check_oldTimeToLive_conformity() and self.check_newTimeToLive_conformity():
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "oldTimeToLive":
                        self.oldTimeToLive = updateData[key]
                        success = True

                    elif key == "newTimeToLive":
                        self.newTimeToLive = updateData[key]
                        success = True

                    else:
                        pass

                if FolderLifeCycleEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = FolderLifeCycleEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'oldTimeToLive': self.oldTimeToLive,
                    'newTimeToLive': self.newTimeToLive
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.oldTimeToLive = data['oldTimeToLive']
                    self.newTimeToLive = data['newTimeToLive']

                    if FolderLifeCycleEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False


                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{FolderLifeCycleEvent.__str__(self)}\
                oldTimeToLive: {self.oldTimeToLive}\n\
                newTimeToLive: {self.newTimeToLive}\n")
        else:
            return NOT_CONFORM_TEXT