"""extra import"""

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.eventAccessError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of invalid event checksum error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an invalid event checksum error"

class InvalidEventChecksum(EventAccessError):
    """
        class contained all basic information/functinality of an invalid event checksum error:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassAccessEvent
                ClassAccessError
                EventEvent
                EventError
                EventAccessError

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

                accessorName: str
                accessType: str
                expectedChecksum: str
                actualChecksum: str
                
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
                    targetId: id of the target event whose checksum is invalid (int)
                    targetClassUuid: uuid of the event whose checksum is invalid (str)
                    targetClassName: class name of the event whose checksum is invalid (str)
                    targetClassId: class id of the event whose checksum is invalid (int)
                    targetClassCode: class code of the event whose checksum is invalid (int)

                target event information:
                    targetEventId: eventId of the target event (int)
                    targetEventType: eventType of the target event (str)
                    targetEventName: event label of the target event (str)
                    targetEventCode: eventCode of the target event (int)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: InvalidEventChecksum)
                    __init_from_json__: method used for initialize the class from json value (return: InvalidEventChecksum)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: InvalidEventChecksum)

                check methods:
                    check_expectedChecksum_conformity: method used for check the conformity of the expectedChecksum attribute (return: bool)
                    check_actualChecksum_conformity: method used for check the conformity of the actualChecksum attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                verify methods:
                    verify_instance_checksum: method used for verify an Event instance checksum and populate mismatch data (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, expectedChecksum: str = "", actualChecksum: str = "", accessorName: str = "", accessType: str = "verify", targetEventId: int = 0, targetEventType: str = "", targetEventName: str = "", targetEventCode: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "eventAccessError", event: str = "invalid event checksum", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_NOT_CONFORM, eventLevel: int = LEVEL_HIGH, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "InvalidEventChecksum", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "InvalidEventChecksum", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            EventAccessError.__init__(self,
                                      accessorName=accessorName,
                                      accessType=accessType,
                                      targetEventId=targetEventId,
                                      targetEventType=targetEventType,
                                      targetEventName=targetEventName,
                                      targetEventCode=targetEventCode,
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

            if self.check_attribute_type_conformity(expectedChecksum, str):
                if self.check_attribute_type_conformity(actualChecksum, str):
                    self._expectedChecksum = expectedChecksum
                    self._actualChecksum = actualChecksum
                else:
                    raise TypeError("actualChecksum must be str")
            else:
                raise TypeError("expectedChecksum must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    InvalidEventChecksum
        """
        self = False

        try:
            if InvalidEventChecksum.check_attribute_type_conformity(data, dict):
                try:
                    self = InvalidEventChecksum(
                        id=data["id"],
                        expectedChecksum=data["expectedChecksum"],
                        actualChecksum=data["actualChecksum"],
                        accessorName=data["accessorName"],
                        accessType=data["accessType"],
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
                    InvalidEventChecksum
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = InvalidEventChecksum.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    InvalidEventChecksum
        """
        self = dictData = False

        try:
            if InvalidEventChecksum.check_attribute_type_conformity(data, bytes):
                self = InvalidEventChecksum.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def expectedChecksum(self):
        return self._expectedChecksum

    @expectedChecksum.setter
    def expectedChecksum(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._expectedChecksum = value
                self.update_update_informations()
            else:
                raise TypeError("expectedChecksum must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def actualChecksum(self):
        return self._actualChecksum

    @actualChecksum.setter
    def actualChecksum(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._actualChecksum = value
                self.update_update_informations()
            else:
                raise TypeError("actualChecksum must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_expectedChecksum_conformity(self):
        expectedChecksumIsConform = False

        if self.check_attribute_type_conformity(self.expectedChecksum, str):
            expectedChecksumIsConform = True

        return expectedChecksumIsConform

    def check_actualChecksum_conformity(self):
        actualChecksumIsConform = False

        if self.check_attribute_type_conformity(self.actualChecksum, str):
            actualChecksumIsConform = True

        return actualChecksumIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if EventAccessError.check_attributes_conformity(self):
            if self.check_expectedChecksum_conformity() and self.check_actualChecksum_conformity():
                attributesAreConform = True

        return attributesAreConform

    """verify methods"""
    def verify_instance_checksum(self, instance: Event, expectedChecksum: str):
        """
            method used for verify an Event instance checksum and populate mismatch data

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Event) and self.check_attribute_type_conformity(expectedChecksum, str):
                if instance.check_conformity():
                    if instance.checksum != expectedChecksum:
                        if self.set_target_from_instance(instance):
                            self.expectedChecksum = expectedChecksum
                            self.actualChecksum = instance.checksum
                            success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "expectedChecksum":
                        self.expectedChecksum = updateData[key]
                        success = True

                    elif key == "actualChecksum":
                        self.actualChecksum = updateData[key]
                        success = True

                    else:
                        pass

                if EventAccessError.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = EventAccessError.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'expectedChecksum': self.expectedChecksum,
                    'actualChecksum': self.actualChecksum
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.expectedChecksum = data['expectedChecksum']
                    self.actualChecksum = data['actualChecksum']

                    if EventAccessError.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False


                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{EventAccessError.__str__(self)}\
                expectedChecksum: {self.expectedChecksum}\n\
                actualChecksum: {self.actualChecksum}\n")
        else:
            return NOT_CONFORM_TEXT