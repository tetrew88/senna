"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all home automation device event of the core"

class HomeAutomationDeviceEvent(ClassEvent):
    """
        class contained all basic information/functionality of all home automation device event of the core:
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

                targetHomeAutomationDeviceName: str
                targetHomeAutomationDeviceRole: str
                targetHomeAutomationDeviceDomicileId: str
                targetHomeAutomationDevicePlaceId: str
                targetHomeAutomationDeviceProtocolName: str
                targetHomeAutomationDeviceEngineName: str
                targetHomeAutomationDeviceIsReachable: bool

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
                    targetId: id of the target home automation device instance (int)
                    targetClassUuid: uuid of the target home automation device instance (str)
                    targetClassName: class name of the target home automation device instance (str)
                    targetClassId: class id of the target home automation device instance (int)
                    targetClassCode: class code of the target home automation device instance (int)

                target home automation device information:
                    targetHomeAutomationDeviceName: name of the target device, chosen by the user (str)
                    targetHomeAutomationDeviceRole: what the target device does in the domicile, example: lighting (str)
                    targetHomeAutomationDeviceDomicileId: identifier of the domicile of the target device (str)
                    targetHomeAutomationDevicePlaceId: identifier of the place of the target device, a room or an exterior (str)
                    targetHomeAutomationDeviceProtocolName: protocol of the target device, its address is never in an event (str)
                    targetHomeAutomationDeviceEngineName: program which controls the target device (str)
                    targetHomeAutomationDeviceIsReachable: allow to know if the target device answers (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceEvent)

                check methods:
                    check_targetHomeAutomationDeviceName_conformity: method used for check the conformity of the targetHomeAutomationDeviceName attribute (return: bool)
                    check_targetHomeAutomationDeviceRole_conformity: method used for check the conformity of the targetHomeAutomationDeviceRole attribute (return: bool)
                    check_targetHomeAutomationDeviceDomicileId_conformity: method used for check the conformity of the targetHomeAutomationDeviceDomicileId attribute (return: bool)
                    check_targetHomeAutomationDevicePlaceId_conformity: method used for check the conformity of the targetHomeAutomationDevicePlaceId attribute (return: bool)
                    check_targetHomeAutomationDeviceProtocolName_conformity: method used for check the conformity of the targetHomeAutomationDeviceProtocolName attribute (return: bool)
                    check_targetHomeAutomationDeviceEngineName_conformity: method used for check the conformity of the targetHomeAutomationDeviceEngineName attribute (return: bool)
                    check_targetHomeAutomationDeviceIsReachable_conformity: method used for check the conformity of the targetHomeAutomationDeviceIsReachable attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and home automation device information from a HomeAutomationDevice instance, refuse other instance (return: bool)
                    set_target_from_homeAutomationDevice: method used for set target class and home automation device information from a HomeAutomationDevice instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetHomeAutomationDeviceName: str = "", targetHomeAutomationDeviceRole: str = "", targetHomeAutomationDeviceDomicileId: str = "", targetHomeAutomationDevicePlaceId: str = "", targetHomeAutomationDeviceProtocolName: str = "", targetHomeAutomationDeviceEngineName: str = "", targetHomeAutomationDeviceIsReachable: bool = False, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "homeAutomationDeviceEvent", event: str = "home automation device event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceName, str) == False:
                raise TypeError("targetHomeAutomationDeviceName must be str")

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceRole, str) == False:
                raise TypeError("targetHomeAutomationDeviceRole must be str")

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceDomicileId, str) == False:
                raise TypeError("targetHomeAutomationDeviceDomicileId must be str")

            if self.check_attribute_type_conformity(targetHomeAutomationDevicePlaceId, str) == False:
                raise TypeError("targetHomeAutomationDevicePlaceId must be str")

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceProtocolName, str) == False:
                raise TypeError("targetHomeAutomationDeviceProtocolName must be str")

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceEngineName, str) == False:
                raise TypeError("targetHomeAutomationDeviceEngineName must be str")

            if self.check_attribute_type_conformity(targetHomeAutomationDeviceIsReachable, bool) == False:
                raise TypeError("targetHomeAutomationDeviceIsReachable must be bool")

            self._targetHomeAutomationDeviceName = targetHomeAutomationDeviceName
            self._targetHomeAutomationDeviceRole = targetHomeAutomationDeviceRole
            self._targetHomeAutomationDeviceDomicileId = targetHomeAutomationDeviceDomicileId
            self._targetHomeAutomationDevicePlaceId = targetHomeAutomationDevicePlaceId
            self._targetHomeAutomationDeviceProtocolName = targetHomeAutomationDeviceProtocolName
            self._targetHomeAutomationDeviceEngineName = targetHomeAutomationDeviceEngineName
            self._targetHomeAutomationDeviceIsReachable = targetHomeAutomationDeviceIsReachable

        except Exception as error:
            raise error

    ###Properties###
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

    @property
    def targetHomeAutomationDeviceRole(self):
        return self._targetHomeAutomationDeviceRole

    @targetHomeAutomationDeviceRole.setter
    def targetHomeAutomationDeviceRole(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetHomeAutomationDeviceRole = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceRole must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDeviceDomicileId(self):
        return self._targetHomeAutomationDeviceDomicileId

    @targetHomeAutomationDeviceDomicileId.setter
    def targetHomeAutomationDeviceDomicileId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetHomeAutomationDeviceDomicileId = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceDomicileId must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDevicePlaceId(self):
        return self._targetHomeAutomationDevicePlaceId

    @targetHomeAutomationDevicePlaceId.setter
    def targetHomeAutomationDevicePlaceId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetHomeAutomationDevicePlaceId = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDevicePlaceId must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDeviceProtocolName(self):
        return self._targetHomeAutomationDeviceProtocolName

    @targetHomeAutomationDeviceProtocolName.setter
    def targetHomeAutomationDeviceProtocolName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetHomeAutomationDeviceProtocolName = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceProtocolName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDeviceEngineName(self):
        return self._targetHomeAutomationDeviceEngineName

    @targetHomeAutomationDeviceEngineName.setter
    def targetHomeAutomationDeviceEngineName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetHomeAutomationDeviceEngineName = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceEngineName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetHomeAutomationDeviceIsReachable(self):
        return self._targetHomeAutomationDeviceIsReachable

    @targetHomeAutomationDeviceIsReachable.setter
    def targetHomeAutomationDeviceIsReachable(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetHomeAutomationDeviceIsReachable = value
                self.update_update_informations()
            else:
                raise TypeError("targetHomeAutomationDeviceIsReachable must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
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

    def check_targetHomeAutomationDeviceRole_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceRole attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceRoleIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDeviceRole, str):
            targetHomeAutomationDeviceRoleIsConform = True

        return targetHomeAutomationDeviceRoleIsConform

    def check_targetHomeAutomationDeviceDomicileId_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceDomicileId attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceDomicileIdIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDeviceDomicileId, str):
            targetHomeAutomationDeviceDomicileIdIsConform = True

        return targetHomeAutomationDeviceDomicileIdIsConform

    def check_targetHomeAutomationDevicePlaceId_conformity(self):
        """
            method used for check the targetHomeAutomationDevicePlaceId attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDevicePlaceIdIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDevicePlaceId, str):
            targetHomeAutomationDevicePlaceIdIsConform = True

        return targetHomeAutomationDevicePlaceIdIsConform

    def check_targetHomeAutomationDeviceProtocolName_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceProtocolName attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceProtocolNameIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDeviceProtocolName, str):
            targetHomeAutomationDeviceProtocolNameIsConform = True

        return targetHomeAutomationDeviceProtocolNameIsConform

    def check_targetHomeAutomationDeviceEngineName_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceEngineName attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceEngineNameIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDeviceEngineName, str):
            targetHomeAutomationDeviceEngineNameIsConform = True

        return targetHomeAutomationDeviceEngineNameIsConform

    def check_targetHomeAutomationDeviceIsReachable_conformity(self):
        """
            method used for check the targetHomeAutomationDeviceIsReachable attribute conformity

                return:
                    bool
        """
        targetHomeAutomationDeviceIsReachableIsConform = False

        if self.check_attribute_type_conformity(self.targetHomeAutomationDeviceIsReachable, bool):
            targetHomeAutomationDeviceIsReachableIsConform = True

        return targetHomeAutomationDeviceIsReachableIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetHomeAutomationDeviceName_conformity()
                    and self.check_targetHomeAutomationDeviceRole_conformity()
                    and self.check_targetHomeAutomationDeviceDomicileId_conformity()
                    and self.check_targetHomeAutomationDevicePlaceId_conformity()
                    and self.check_targetHomeAutomationDeviceProtocolName_conformity()
                    and self.check_targetHomeAutomationDeviceEngineName_conformity()
                    and self.check_targetHomeAutomationDeviceIsReachable_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: HomeAutomationDevice):
        """
            method used for set target class and home automation device information from a HomeAutomationDevice instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, HomeAutomationDevice):
                if self.set_target_from_homeAutomationDevice(instance):
                    success = True

        return success

    def set_target_from_homeAutomationDevice(self, targetHomeAutomationDevice: HomeAutomationDevice):
        """
            method used for set target class and home automation device information from a HomeAutomationDevice instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetHomeAutomationDevice, HomeAutomationDevice):
                if targetHomeAutomationDevice.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetHomeAutomationDevice):
                        self.targetHomeAutomationDeviceName = targetHomeAutomationDevice.homeAutomationDeviceName
                        self.targetHomeAutomationDeviceRole = targetHomeAutomationDevice.homeAutomationDeviceRole
                        self.targetHomeAutomationDeviceDomicileId = targetHomeAutomationDevice.homeAutomationDeviceDomicileId
                        self.targetHomeAutomationDevicePlaceId = targetHomeAutomationDevice.homeAutomationDevicePlaceId
                        self.targetHomeAutomationDeviceProtocolName = targetHomeAutomationDevice.homeAutomationDeviceProtocolName
                        self.targetHomeAutomationDeviceEngineName = targetHomeAutomationDevice.homeAutomationDeviceEngineName
                        self.targetHomeAutomationDeviceIsReachable = targetHomeAutomationDevice.homeAutomationDeviceIsReachable
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetHomeAutomationDeviceName":
                        self.targetHomeAutomationDeviceName = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceRole":
                        self.targetHomeAutomationDeviceRole = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceDomicileId":
                        self.targetHomeAutomationDeviceDomicileId = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDevicePlaceId":
                        self.targetHomeAutomationDevicePlaceId = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceProtocolName":
                        self.targetHomeAutomationDeviceProtocolName = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceEngineName":
                        self.targetHomeAutomationDeviceEngineName = updateData[key]
                        success = True

                    elif key == "targetHomeAutomationDeviceIsReachable":
                        self.targetHomeAutomationDeviceIsReachable = updateData[key]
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
                    'targetHomeAutomationDeviceName': self.targetHomeAutomationDeviceName,
                    'targetHomeAutomationDeviceRole': self.targetHomeAutomationDeviceRole,
                    'targetHomeAutomationDeviceDomicileId': self.targetHomeAutomationDeviceDomicileId,
                    'targetHomeAutomationDevicePlaceId': self.targetHomeAutomationDevicePlaceId,
                    'targetHomeAutomationDeviceProtocolName': self.targetHomeAutomationDeviceProtocolName,
                    'targetHomeAutomationDeviceEngineName': self.targetHomeAutomationDeviceEngineName,
                    'targetHomeAutomationDeviceIsReachable': self.targetHomeAutomationDeviceIsReachable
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
                    self.targetHomeAutomationDeviceName = data['targetHomeAutomationDeviceName']
                    self.targetHomeAutomationDeviceRole = data['targetHomeAutomationDeviceRole']
                    self.targetHomeAutomationDeviceDomicileId = data['targetHomeAutomationDeviceDomicileId']
                    self.targetHomeAutomationDevicePlaceId = data['targetHomeAutomationDevicePlaceId']
                    self.targetHomeAutomationDeviceProtocolName = data['targetHomeAutomationDeviceProtocolName']
                    self.targetHomeAutomationDeviceEngineName = data['targetHomeAutomationDeviceEngineName']
                    self.targetHomeAutomationDeviceIsReachable = data['targetHomeAutomationDeviceIsReachable']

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
                targetHomeAutomationDeviceName: {self.targetHomeAutomationDeviceName}\n\
                targetHomeAutomationDeviceRole: {self.targetHomeAutomationDeviceRole}\n\
                targetHomeAutomationDeviceDomicileId: {self.targetHomeAutomationDeviceDomicileId}\n\
                targetHomeAutomationDevicePlaceId: {self.targetHomeAutomationDevicePlaceId}\n\
                targetHomeAutomationDeviceProtocolName: {self.targetHomeAutomationDeviceProtocolName}\n\
                targetHomeAutomationDeviceEngineName: {self.targetHomeAutomationDeviceEngineName}\n\
                targetHomeAutomationDeviceIsReachable: {self.targetHomeAutomationDeviceIsReachable}\n")
        else:
            return NOT_CONFORM_TEXT
