"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device value event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all home automation device value event of the core"

class HomeAutomationDeviceValueEvent(ClassEvent):
    """
        class contained all basic information/functionality of all home automation device value event of the core:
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
                    targetId: id of the target home automation device value instance (int)
                    targetClassUuid: uuid of the target home automation device value instance (str)
                    targetClassName: class name of the target home automation device value instance (str)
                    targetClassId: class id of the target home automation device value instance (int)
                    targetClassCode: class code of the target home automation device value instance (int)

                target home automation device value information:
                    targetHomeAutomationDeviceValueKey: key of the target value, unique in its device, example: brightness (str)
                    targetHomeAutomationDeviceValueName: name of the target value, shown to the user (str)
                    targetHomeAutomationDeviceValueConfirmed: last content given by the device (bool, int, float or str (None: unknown, or secret))
                    targetHomeAutomationDeviceValueRequested: content asked by the user, waiting for the answer of the device (bool, int, float or str (None: nothing is asked, or secret))
                    targetHomeAutomationDeviceValueIsSecret: allow to know if the content of the target value is secret, it is then never in the event (bool)
                    targetHomeAutomationDeviceUuid: uuid of the device which has the value, given by set_device (str)
                    targetHomeAutomationDeviceName: name of the device which has the value, given by set_device (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceValueEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceValueEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceValueEvent)

                check methods:
                    check_targetHomeAutomationDeviceValueKey_conformity: method used for check the conformity of the targetHomeAutomationDeviceValueKey attribute (return: bool)
                    check_targetHomeAutomationDeviceValueName_conformity: method used for check the conformity of the targetHomeAutomationDeviceValueName attribute (return: bool)
                    check_targetHomeAutomationDeviceValueConfirmed_conformity: method used for check the conformity of the targetHomeAutomationDeviceValueConfirmed attribute (return: bool)
                    check_targetHomeAutomationDeviceValueRequested_conformity: method used for check the conformity of the targetHomeAutomationDeviceValueRequested attribute (return: bool)
                    check_targetHomeAutomationDeviceValueIsSecret_conformity: method used for check the conformity of the targetHomeAutomationDeviceValueIsSecret attribute (return: bool)
                    check_targetHomeAutomationDeviceUuid_conformity: method used for check the conformity of the targetHomeAutomationDeviceUuid attribute (return: bool)
                    check_targetHomeAutomationDeviceName_conformity: method used for check the conformity of the targetHomeAutomationDeviceName attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and home automation device value information from a HomeAutomationDeviceValue instance, refuse other instance (return: bool)
                    set_target_from_homeAutomationDeviceValue: method used for set target class and home automation device value information from a HomeAutomationDeviceValue instance (return: bool)
                    set_device: method used for set the information of the device which has the value (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetHomeAutomationDeviceValueKey: str = "", targetHomeAutomationDeviceValueName: str = "", targetHomeAutomationDeviceValueConfirmed: object = None, targetHomeAutomationDeviceValueRequested: object = None, targetHomeAutomationDeviceValueIsSecret: bool = False, targetHomeAutomationDeviceUuid: str = "", targetHomeAutomationDeviceName: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "homeAutomationDeviceValueEvent", event: str = "home automation device value event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceValueEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceValueEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceValueKey, str) == False:
                raise TypeError("targetHomeAutomationDeviceValueKey must be str")

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceValueName, str) == False:
                raise TypeError("targetHomeAutomationDeviceValueName must be str")

            if (targetHomeAutomationDeviceValueConfirmed is None or HomeAutomationDeviceValue.check_value_type_conformity(targetHomeAutomationDeviceValueConfirmed)) == False:
                raise TypeError("targetHomeAutomationDeviceValueConfirmed must be bool, int, float, str or None")

            if (targetHomeAutomationDeviceValueRequested is None or HomeAutomationDeviceValue.check_value_type_conformity(targetHomeAutomationDeviceValueRequested)) == False:
                raise TypeError("targetHomeAutomationDeviceValueRequested must be bool, int, float, str or None")

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceValueIsSecret, bool) == False:
                raise TypeError("targetHomeAutomationDeviceValueIsSecret must be bool")

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceUuid, str) == False:
                raise TypeError("targetHomeAutomationDeviceUuid must be str")

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceName, str) == False:
                raise TypeError("targetHomeAutomationDeviceName must be str")

            self._targetHomeAutomationDeviceValueKey = targetHomeAutomationDeviceValueKey
            self._targetHomeAutomationDeviceValueName = targetHomeAutomationDeviceValueName
            self._targetHomeAutomationDeviceValueConfirmed = targetHomeAutomationDeviceValueConfirmed
            self._targetHomeAutomationDeviceValueRequested = targetHomeAutomationDeviceValueRequested
            self._targetHomeAutomationDeviceValueIsSecret = targetHomeAutomationDeviceValueIsSecret
            self._targetHomeAutomationDeviceUuid = targetHomeAutomationDeviceUuid
            self._targetHomeAutomationDeviceName = targetHomeAutomationDeviceName

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetHomeAutomationDeviceValueKey(self):
        return self._targetHomeAutomationDeviceValueKey

    @targetHomeAutomationDeviceValueKey.setter
    def targetHomeAutomationDeviceValueKey(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetHomeAutomationDeviceValueKey = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceValueKey must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDeviceValueName(self):
        return self._targetHomeAutomationDeviceValueName

    @targetHomeAutomationDeviceValueName.setter
    def targetHomeAutomationDeviceValueName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetHomeAutomationDeviceValueName = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceValueName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDeviceValueConfirmed(self):
        return self._targetHomeAutomationDeviceValueConfirmed

    @targetHomeAutomationDeviceValueConfirmed.setter
    def targetHomeAutomationDeviceValueConfirmed(self, value):
        if self.readOnly == False:
            if value is None or HomeAutomationDeviceValue.check_value_type_conformity(value):
                self._targetHomeAutomationDeviceValueConfirmed = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceValueConfirmed must be bool, int, float, str or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDeviceValueRequested(self):
        return self._targetHomeAutomationDeviceValueRequested

    @targetHomeAutomationDeviceValueRequested.setter
    def targetHomeAutomationDeviceValueRequested(self, value):
        if self.readOnly == False:
            if value is None or HomeAutomationDeviceValue.check_value_type_conformity(value):
                self._targetHomeAutomationDeviceValueRequested = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceValueRequested must be bool, int, float, str or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDeviceValueIsSecret(self):
        return self._targetHomeAutomationDeviceValueIsSecret

    @targetHomeAutomationDeviceValueIsSecret.setter
    def targetHomeAutomationDeviceValueIsSecret(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetHomeAutomationDeviceValueIsSecret = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceValueIsSecret must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDeviceUuid(self):
        return self._targetHomeAutomationDeviceUuid

    @targetHomeAutomationDeviceUuid.setter
    def targetHomeAutomationDeviceUuid(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetHomeAutomationDeviceUuid = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceUuid must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDeviceName(self):
        return self._targetHomeAutomationDeviceName

    @targetHomeAutomationDeviceName.setter
    def targetHomeAutomationDeviceName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetHomeAutomationDeviceName = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceName must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetHomeAutomationDeviceValueKey_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceValueKey attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceValueKeyIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDeviceValueKey, str):
            targetHomeAutomationDeviceValueKeyIsConform = True

        return targetHomeAutomationDeviceValueKeyIsConform

    def check_targetHomeAutomationDeviceValueName_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceValueName attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceValueNameIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDeviceValueName, str):
            targetHomeAutomationDeviceValueNameIsConform = True

        return targetHomeAutomationDeviceValueNameIsConform

    def check_targetHomeAutomationDeviceValueConfirmed_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceValueConfirmed attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceValueConfirmedIsConform = False

        if self.targetHomeAutomationDeviceValueConfirmed is None or HomeAutomationDeviceValue.check_value_type_conformity(self.targetHomeAutomationDeviceValueConfirmed):
            targetHomeAutomationDeviceValueConfirmedIsConform = True

        return targetHomeAutomationDeviceValueConfirmedIsConform

    def check_targetHomeAutomationDeviceValueRequested_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceValueRequested attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceValueRequestedIsConform = False

        if self.targetHomeAutomationDeviceValueRequested is None or HomeAutomationDeviceValue.check_value_type_conformity(self.targetHomeAutomationDeviceValueRequested):
            targetHomeAutomationDeviceValueRequestedIsConform = True

        return targetHomeAutomationDeviceValueRequestedIsConform

    def check_targetHomeAutomationDeviceValueIsSecret_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceValueIsSecret attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceValueIsSecretIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDeviceValueIsSecret, bool):
            targetHomeAutomationDeviceValueIsSecretIsConform = True

        return targetHomeAutomationDeviceValueIsSecretIsConform

    def check_targetHomeAutomationDeviceUuid_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceUuid attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceUuidIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDeviceUuid, str):
            targetHomeAutomationDeviceUuidIsConform = True

        return targetHomeAutomationDeviceUuidIsConform

    def check_targetHomeAutomationDeviceName_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceName attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceNameIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDeviceName, str):
            targetHomeAutomationDeviceNameIsConform = True

        return targetHomeAutomationDeviceNameIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetHomeAutomationDeviceValueKey_conformity()
                    and self.check_targetHomeAutomationDeviceValueName_conformity()
                    and self.check_targetHomeAutomationDeviceValueConfirmed_conformity()
                    and self.check_targetHomeAutomationDeviceValueRequested_conformity()
                    and self.check_targetHomeAutomationDeviceValueIsSecret_conformity()
                    and self.check_targetHomeAutomationDeviceUuid_conformity()
                    and self.check_targetHomeAutomationDeviceName_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: HomeAutomationDeviceValue):
        """
            method used for set target class and home automation device value information from a HomeAutomationDeviceValue instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, HomeAutomationDeviceValue):
                if self.set_target_from_homeAutomationDeviceValue(instance):
                    success = True

        return success

    def set_target_from_homeAutomationDeviceValue(self, targetHomeAutomationDeviceValue: HomeAutomationDeviceValue):
        """
            method used for set target class and home automation device value information from a HomeAutomationDeviceValue instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetHomeAutomationDeviceValue, HomeAutomationDeviceValue):
                if targetHomeAutomationDeviceValue.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetHomeAutomationDeviceValue):
                        self.targetHomeAutomationDeviceValueKey = targetHomeAutomationDeviceValue.homeAutomationDeviceValueKey
                        self.targetHomeAutomationDeviceValueName = targetHomeAutomationDeviceValue.homeAutomationDeviceValueName
                        self.targetHomeAutomationDeviceValueIsSecret = targetHomeAutomationDeviceValue.homeAutomationDeviceValueIsSecret

                        # a secret content is never in an event
                        if targetHomeAutomationDeviceValue.homeAutomationDeviceValueIsSecret:
                            self.targetHomeAutomationDeviceValueConfirmed = None
                            self.targetHomeAutomationDeviceValueRequested = None
                        else:
                            self.targetHomeAutomationDeviceValueConfirmed = targetHomeAutomationDeviceValue.homeAutomationDeviceValueConfirmed
                            self.targetHomeAutomationDeviceValueRequested = targetHomeAutomationDeviceValue.homeAutomationDeviceValueRequested

                        success = True

        return success

    def set_device(self, device: HomeAutomationDevice):
        """
            method used for set the information of the device which has the value (a value does not know its device)

                example:
                    event.set_target_from_instance(device.get_value("brightness"))
                    event.set_device(device)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(device, HomeAutomationDevice):
                if device.check_conformity():
                    self.targetHomeAutomationDeviceUuid = device.uuid
                    self.targetHomeAutomationDeviceName = device.homeAutomationDeviceName
                    success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetHomeAutomationDeviceValueKey":
                        self.targetHomeAutomationDeviceValueKey = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceValueName":
                        self.targetHomeAutomationDeviceValueName = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceValueConfirmed":
                        self.targetHomeAutomationDeviceValueConfirmed = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceValueRequested":
                        self.targetHomeAutomationDeviceValueRequested = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceValueIsSecret":
                        self.targetHomeAutomationDeviceValueIsSecret = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceUuid":
                        self.targetHomeAutomationDeviceUuid = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceName":
                        self.targetHomeAutomationDeviceName = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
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
                    'targetHomeAutomationDeviceValueKey': self.targetHomeAutomationDeviceValueKey,
                    'targetHomeAutomationDeviceValueName': self.targetHomeAutomationDeviceValueName,
                    'targetHomeAutomationDeviceValueConfirmed': self.targetHomeAutomationDeviceValueConfirmed,
                    'targetHomeAutomationDeviceValueRequested': self.targetHomeAutomationDeviceValueRequested,
                    'targetHomeAutomationDeviceValueIsSecret': self.targetHomeAutomationDeviceValueIsSecret,
                    'targetHomeAutomationDeviceUuid': self.targetHomeAutomationDeviceUuid,
                    'targetHomeAutomationDeviceName': self.targetHomeAutomationDeviceName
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
                    self.targetHomeAutomationDeviceValueKey = data['targetHomeAutomationDeviceValueKey']
                    self.targetHomeAutomationDeviceValueName = data['targetHomeAutomationDeviceValueName']
                    self.targetHomeAutomationDeviceValueConfirmed = data['targetHomeAutomationDeviceValueConfirmed']
                    self.targetHomeAutomationDeviceValueRequested = data['targetHomeAutomationDeviceValueRequested']
                    self.targetHomeAutomationDeviceValueIsSecret = data['targetHomeAutomationDeviceValueIsSecret']
                    self.targetHomeAutomationDeviceUuid = data['targetHomeAutomationDeviceUuid']
                    self.targetHomeAutomationDeviceName = data['targetHomeAutomationDeviceName']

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
                targetHomeAutomationDeviceValueKey: {self.targetHomeAutomationDeviceValueKey}\n\
                targetHomeAutomationDeviceValueName: {self.targetHomeAutomationDeviceValueName}\n\
                targetHomeAutomationDeviceValueConfirmed: {self.targetHomeAutomationDeviceValueConfirmed!r}\n\
                targetHomeAutomationDeviceValueRequested: {self.targetHomeAutomationDeviceValueRequested!r}\n\
                targetHomeAutomationDeviceValueIsSecret: {self.targetHomeAutomationDeviceValueIsSecret}\n\
                targetHomeAutomationDeviceUuid: {self.targetHomeAutomationDeviceUuid}\n\
                targetHomeAutomationDeviceName: {self.targetHomeAutomationDeviceName}\n")
        else:
            return NOT_CONFORM_TEXT
