"""extra import"""

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAccessErrors.homeAutomationDeviceValueAccessError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of invalid home automation device value checksum error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of an invalid home automation device value checksum error"

class InvalidHomeAutomationDeviceValueChecksum(HomeAutomationDeviceValueAccessError):
    """
        class contained all basic information/functionality of an invalid home automation device value checksum error:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassAccessEvent
                ClassAccessError
                HomeAutomationDeviceValueEvent
                HomeAutomationDeviceValueError
                HomeAutomationDeviceValueAccessError

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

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

                targetHomeAutomationDeviceValueKey: str
                targetHomeAutomationDeviceValueName: str
                targetHomeAutomationDeviceValueConfirmed: bool, int, float or str
                targetHomeAutomationDeviceValueRequested: bool, int, float or str
                targetHomeAutomationDeviceValueIsSecret: bool
                targetHomeAutomationDeviceUuid: str
                targetHomeAutomationDeviceName: str

                accessorName: str
                accessType: str
                expectedChecksum: str
                actualChecksum: str

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                event informations:
                    eventId: id of the event (int)
                    eventType: type of the event, by default its family (str)
                    event: short text of what happened, it is also the message of the exception (str)
                    subEvent: free text used for give more precision on the event (str)
                    eventDatetime: datetime of the event, in UTC (datetime) (readonly)
                    strEventDatetime: text in the local time of the computer (str) (readonly)
                    eventDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)
                    eventCode: code of the event, see the error code values of globalValues (int (0: no code))
                    eventLevel: level of the event (int (0: default, 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed, see treat and untreat (bool)

                target information:
                    targetId: id of the target home automation device value whose checksum is invalid (int)
                    targetClassUuid: uuid of the home automation device value whose checksum is invalid (str)
                    targetClassName: class name of the home automation device value whose checksum is invalid (str)
                    targetClassId: class id of the home automation device value whose checksum is invalid (int)
                    targetClassCode: class code of the home automation device value whose checksum is invalid (int)

                target home automation device value information:
                    targetHomeAutomationDeviceValueKey: key of the target value, unique in its device, example: brightness (str)
                    targetHomeAutomationDeviceValueName: name of the target value, shown to the user (str)
                    targetHomeAutomationDeviceValueConfirmed: last content given by the device (bool, int, float or str (None: unknown, or secret))
                    targetHomeAutomationDeviceValueRequested: content asked by the user, waiting for the answer of the device (bool, int, float or str (None: nothing is asked, or secret))
                    targetHomeAutomationDeviceValueIsSecret: allow to know if the content of the target value is secret, it is then never in the event (bool)
                    targetHomeAutomationDeviceUuid: uuid of the device which has the value, given by set_device (str)
                    targetHomeAutomationDeviceName: name of the device which has the value, given by set_device (str)

                access & checksum information:
                    accessorName: name or identifier of the entity verifying the checksum (str)
                    accessType: type of access performed (str: verify)
                    expectedChecksum: expected SHA-256 checksum value (str)
                    actualChecksum: actual computed SHA-256 checksum value of the target instance (str)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: InvalidHomeAutomationDeviceValueChecksum)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: InvalidHomeAutomationDeviceValueChecksum)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: InvalidHomeAutomationDeviceValueChecksum)

                check methods:
                    check_expectedChecksum_conformity: method used for check the conformity of the expectedChecksum attribute (return: bool)
                    check_actualChecksum_conformity: method used for check the conformity of the actualChecksum attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                verify methods:
                    verify_instance_checksum: method used for verify a HomeAutomationDeviceValue instance checksum and populate mismatch data (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, expectedChecksum: str = "", actualChecksum: str = "", accessorName: str = "", accessType: str = "verify", targetHomeAutomationDeviceValueKey: str = "", targetHomeAutomationDeviceValueName: str = "", targetHomeAutomationDeviceValueConfirmed: object = None, targetHomeAutomationDeviceValueRequested: object = None, targetHomeAutomationDeviceValueIsSecret: bool = False, targetHomeAutomationDeviceUuid: str = "", targetHomeAutomationDeviceName: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "homeAutomationDeviceValueAccessError", event: str = "invalid home automation device value checksum", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_NOT_CONFORM, eventLevel: int = LEVEL_HIGH, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "InvalidHomeAutomationDeviceValueChecksum", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "InvalidHomeAutomationDeviceValueChecksum", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            HomeAutomationDeviceValueAccessError.__init__(self,
                                                          accessorName=accessorName,
                                                          accessType=accessType,
                                                          targetHomeAutomationDeviceValueKey=targetHomeAutomationDeviceValueKey,
                                                          targetHomeAutomationDeviceValueName=targetHomeAutomationDeviceValueName,
                                                          targetHomeAutomationDeviceValueConfirmed=targetHomeAutomationDeviceValueConfirmed,
                                                          targetHomeAutomationDeviceValueRequested=targetHomeAutomationDeviceValueRequested,
                                                          targetHomeAutomationDeviceValueIsSecret=targetHomeAutomationDeviceValueIsSecret,
                                                          targetHomeAutomationDeviceUuid=targetHomeAutomationDeviceUuid,
                                                          targetHomeAutomationDeviceName=targetHomeAutomationDeviceName,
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
        """
            method used for check the expectedChecksum attribute conformity

                return:
                    bool
        """
        expectedChecksumIsConform = False

        if self.check_attribute_type_conformity(self.expectedChecksum, str):
            expectedChecksumIsConform = True

        return expectedChecksumIsConform

    def check_actualChecksum_conformity(self):
        """
            method used for check the actualChecksum attribute conformity

                return:
                    bool
        """
        actualChecksumIsConform = False

        if self.check_attribute_type_conformity(self.actualChecksum, str):
            actualChecksumIsConform = True

        return actualChecksumIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if HomeAutomationDeviceValueAccessError.check_attributes_conformity(self):
            if self.check_expectedChecksum_conformity() and self.check_actualChecksum_conformity():
                attributesAreConform = True

        return attributesAreConform

    """verify methods"""
    def verify_instance_checksum(self, instance: HomeAutomationDeviceValue, expectedChecksum: str):
        """
            method used for verify a HomeAutomationDeviceValue instance checksum and populate mismatch data

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, HomeAutomationDeviceValue) and self.check_attribute_type_conformity(expectedChecksum, str):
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

                # the mother updates its own attributes
                if HomeAutomationDeviceValueAccessError.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = HomeAutomationDeviceValueAccessError.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'expectedChecksum': self.expectedChecksum,
                    'actualChecksum': self.actualChecksum
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.expectedChecksum = data['expectedChecksum']
                    self.actualChecksum = data['actualChecksum']

                    if HomeAutomationDeviceValueAccessError.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{HomeAutomationDeviceValueAccessError.__str__(self)}\
                expectedChecksum: {self.expectedChecksum}\n\
                actualChecksum: {self.actualChecksum}\n")
        else:
            return NOT_CONFORM_TEXT
