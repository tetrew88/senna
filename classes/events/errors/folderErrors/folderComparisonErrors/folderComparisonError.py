"""extra import"""

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.classComparisonError import *
from classes.events.errors.folderErrors.folderError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of folder comparison error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all folder comparison error of the core"

class FolderComparisonError(ClassComparisonError, FolderError):
    """
        class contained all basic information/functinality of all folder comparison error of the core:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassComparisonEvent
                ClassComparisonError
                FolderEvent
                FolderError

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
                    targetId: id of the primary target folder involved in the comparison error (int)
                    targetClassUuid: uuid of the primary target folder (str)
                    targetClassName: class name of the primary target folder (str)
                    targetClassId: class id of the primary target folder (int)
                    targetClassCode: class code of the primary target folder (int)

                target folder information:
                    targetFolderPath: folderPath of the target folder (str)
                    targetFolderName: folderName of the target folder (str)
                    targetFolderSize: folderSize of the target folder (int(-1: content of the folder not analyzed))
                    targetFolderFileCount: folderFileCount of the target folder (int(-1: content of the folder not analyzed))

                compared information:
                    comparedId: id of the secondary compared folder (int)
                    comparedClassUuid: uuid of the secondary compared folder (str)
                    comparedClassName: class name of the secondary compared folder (str)
                    comparedClassId: class id of the secondary compared folder (int)
                    comparedClassCode: class code of the secondary compared folder (int)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: FolderComparisonError)
                    __init_from_json__: method used for initialize the class from json value (return: FolderComparisonError)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: FolderComparisonError)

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

    def __init__(self, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetFolderPath: str = "", targetFolderName: str = "", targetFolderSize: int = -1, targetFolderFileCount: int = -1, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "folderComparisonError", event: str = "folder comparison error", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_FAILURE, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "FolderComparisonError", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "FolderComparisonError", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ClassComparisonError.__init__(self,
                                          comparedId=comparedId,
                                          comparedClassUuid=comparedClassUuid,
                                          comparedClassName=comparedClassName,
                                          comparedClassId=comparedClassId,
                                          comparedClassCode=comparedClassCode,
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
                    FolderComparisonError
        """
        self = False

        try:
            if FolderComparisonError.check_attribute_type_conformity(data, dict):
                try:
                    self = FolderComparisonError(
                        id=data["id"],
                        comparedId=data["comparedId"],
                        comparedClassUuid=data["comparedClassUuid"],
                        comparedClassName=data["comparedClassName"],
                        comparedClassId=data["comparedClassId"],
                        comparedClassCode=data["comparedClassCode"],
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
                    FolderComparisonError
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = FolderComparisonError.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    FolderComparisonError
        """
        self = dictData = False

        try:
            if FolderComparisonError.check_attribute_type_conformity(data, bytes):
                self = FolderComparisonError.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassComparisonError.check_attributes_conformity(self):
            if (self.check_targetFolderSize_conformity() and self.check_targetFolderPath_conformity()
                    and self.check_targetFolderName_conformity() and self.check_targetFolderFileCount_conformity()):
                attributesAreConform = True

        return attributesAreConform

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

                if ClassComparisonError.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = ClassComparisonError.to_dict(self, excludeChecksum)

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

                    if ClassComparisonError.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{ClassComparisonError.__str__(self)}\
                targetFolderPath: {self.targetFolderPath}\n\
                targetFolderName: {self.targetFolderName}\n\
                targetFolderSize: {self.targetFolderSize}\n\
                targetFolderFileCount: {self.targetFolderFileCount}\n")
        else:
            return NOT_CONFORM_TEXT