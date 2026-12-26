"""extra import"""

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.classComparisonError import *
from classes.events.errors.eventErrors.eventError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of event comparison error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all event comparison error of the core"

class EventComparisonError(ClassComparisonError, EventError):
    """
        class contained all basic information/functinality of all event comparison error of the core:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassComparisonEvent
                ClassComparisonError
                EventEvent
                EventError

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

                targetEventId: int
                targetEventType: str
                targetEventName: str
                targetEventCode: int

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
                    targetId: id of the primary target event involved in the comparison error (int)
                    targetClassUuid: uuid of the primary target event (str)
                    targetClassName: class name of the primary target event (str)
                    targetClassId: class id of the primary target event (int)
                    targetClassCode: class code of the primary target event (int)

                target event information:
                    targetEventId: eventId of the target event (int)
                    targetEventType: eventType of the target event (str)
                    targetEventName: event label of the target event (str)
                    targetEventCode: eventCode of the target event (int)

                compared information:
                    comparedId: id of the secondary compared event (int)
                    comparedClassUuid: uuid of the secondary compared event (str)
                    comparedClassName: class name of the secondary compared event (str)
                    comparedClassId: class id of the secondary compared event (int)
                    comparedClassCode: class code of the secondary compared event (int)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: EventComparisonError)
                    __init_from_json__: method used for initialize the class from json value (return: EventComparisonError)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: EventComparisonError)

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

    def __init__(self, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetEventId: int = 0, targetEventType: str = "", targetEventName: str = "", targetEventCode: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "eventComparisonError", event: str = "event comparison error", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_FAILURE, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "EventComparisonError", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EventComparisonError", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetEventId, int):
                if self.check_attribute_type_conformity(targetEventType, str):
                    if self.check_attribute_type_conformity(targetEventName, str):
                        if self.check_attribute_type_conformity(targetEventCode, int):
                            self._targetEventId = targetEventId
                            self._targetEventType = targetEventType
                            self._targetEventName = targetEventName
                            self._targetEventCode = targetEventCode
                        else:
                            raise TypeError("targetEventCode must be int")
                    else:
                        raise TypeError("targetEventName must be str")
                else:
                    raise TypeError("targetEventType must be str")
            else:
                raise TypeError("targetEventId must be int")

        except Exception as error:
            raise error


    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    EventComparisonError
        """
        self = False

        try:
            if EventComparisonError.check_attribute_type_conformity(data, dict):
                try:
                    self = EventComparisonError(
                        id=data["id"],
                        comparedId=data["comparedId"],
                        comparedClassUuid=data["comparedClassUuid"],
                        comparedClassName=data["comparedClassName"],
                        comparedClassId=data["comparedClassId"],
                        comparedClassCode=data["comparedClassCode"],
                        targetEventId=data["targetEventId"],
                        targetEventType=data["targetEventType"],
                        targetEventName=data["targetEventName"],
                        targetEventCode=data["targetEventCode"],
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
                    EventComparisonError
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = EventComparisonError.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    EventComparisonError
        """
        self = dictData = False

        try:
            if EventComparisonError.check_attribute_type_conformity(data, bytes):
                self = EventComparisonError.__init_from_json__(data.decode(BYTES_ENCODING))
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
            if (self.check_targetEventId_conformity() and self.check_targetEventType_conformity()
                    and self.check_targetEventName_conformity() and self.check_targetEventCode_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetEventId":
                        self.targetEventId = updateData[key]
                        success = True

                    elif key == "targetEventType":
                        self.targetEventType = updateData[key]
                        success = True

                    elif key == "targetEventName":
                        self.targetEventName = updateData[key]
                        success = True

                    elif key == "targetEventCode":
                        self.targetEventCode = updateData[key]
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
                    'targetEventId': self.targetEventId,
                    'targetEventType': self.targetEventType,
                    'targetEventName': self.targetEventName,
                    'targetEventCode': self.targetEventCode
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.targetEventId = data['targetEventId']
                    self.targetEventType = data['targetEventType']
                    self.targetEventName = data['targetEventName']
                    self.targetEventCode = data['targetEventCode']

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
                targetEventId: {self.targetEventId}\n\
                targetEventType: {self.targetEventType}\n\
                targetEventName: {self.targetEventName}\n\
                targetEventCode: {self.targetEventCode}\n")
        else:
            return NOT_CONFORM_TEXT