"""extra import"""

"""core imports"""
from classes.events.errors.classErrors.classAttributeNotConform import *
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of system component attribute not conform error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a system component attribute not conform error"

class SystemComponentAttributeNotConform(ClassAttributeNotConform, SystemComponentError):
    """
        class contained all basic information/functinality of a system component attribute not conform error:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassAttributeNotConform
                SystemComponentEvent
                SystemComponentError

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

                targetComponentName: str
                targetComponentType: str
                targetSystemId: int

                attributeName: str
                expectedType: str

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
                    targetId: id of the target system component whose attribute is not conform (int)
                    targetClassUuid: uuid of the system component whose attribute is not conform (str)
                    targetClassName: class name of the system component whose attribute is not conform (str)
                    targetClassId: class id of the system component whose attribute is not conform (int)
                    targetClassCode: class code of the system component whose attribute is not conform (int)

                target system component information:
                    targetComponentName: componentName of the target system component (str)
                    targetComponentType: componentType of the target system component (str)
                    targetSystemId: systemId of the target system component (int)

                attribute conformity information:
                    attributeName: name of the non-conform attribute (str)
                    expectedType: expected type name of the non-conform attribute (str)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: SystemComponentAttributeNotConform)
                    __init_from_json__: method used for initialize the class from json value (return: SystemComponentAttributeNotConform)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: SystemComponentAttributeNotConform)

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

    def __init__(self, attributeName: str = "", expectedType: str = "", targetComponentName: str = "", targetComponentType: str = "", targetSystemId: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "systemComponentError", event: str = "system component attribute not conform", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_NOT_CONFORM, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "SystemComponentAttributeNotConform", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemComponentAttributeNotConform", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ClassAttributeNotConform.__init__(self,
                                              attributeName=attributeName,
                                              expectedType=expectedType,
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

            if self.check_attribute_type_conformity(targetComponentName, str):
                if self.check_attribute_type_conformity(targetComponentType, str):
                    if self.check_attribute_type_conformity(targetSystemId, int):
                        self._targetComponentName = targetComponentName
                        self._targetComponentType = targetComponentType
                        self._targetSystemId = targetSystemId
                    else:
                        raise TypeError("targetSystemId must be int")
                else:
                    raise TypeError("targetComponentType must be str")
            else:
                raise TypeError("targetComponentName must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    SystemComponentAttributeNotConform
        """
        self = False

        try:
            if SystemComponentAttributeNotConform.check_attribute_type_conformity(data, dict):
                try:
                    self = SystemComponentAttributeNotConform(
                        id=data["id"],
                        attributeName=data["attributeName"],
                        expectedType=data["expectedType"],
                        targetComponentName=data["targetComponentName"],
                        targetComponentType=data["targetComponentType"],
                        targetSystemId=data["targetSystemId"],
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
                    SystemComponentAttributeNotConform
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = SystemComponentAttributeNotConform.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    SystemComponentAttributeNotConform
        """
        self = dictData = False

        try:
            if SystemComponentAttributeNotConform.check_attribute_type_conformity(data, bytes):
                self = SystemComponentAttributeNotConform.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassAttributeNotConform.check_attributes_conformity(self):
            if (self.check_targetComponentName_conformity()
                    and self.check_targetComponentType_conformity()
                    and self.check_targetSystemId_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetComponentName":
                        self.targetComponentName = updateData[key]
                        success = True

                    elif key == "targetComponentType":
                        self.targetComponentType = updateData[key]
                        success = True

                    elif key == "targetSystemId":
                        self.targetSystemId = updateData[key]
                        success = True

                    else:
                        pass

                if ClassAttributeNotConform.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = ClassAttributeNotConform.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'targetComponentName': self.targetComponentName,
                    'targetComponentType': self.targetComponentType,
                    'targetSystemId': self.targetSystemId
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetComponentName = data['targetComponentName']
                    self.targetComponentType = data['targetComponentType']
                    self.targetSystemId = data['targetSystemId']

                    if ClassAttributeNotConform.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{ClassAttributeNotConform.__str__(self)}\
                targetComponentName: {self.targetComponentName}\n\
                targetComponentType: {self.targetComponentType}\n\
                targetSystemId: {self.targetSystemId}\n")
        else:
            return NOT_CONFORM_TEXT
