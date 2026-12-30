"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of protocol device operation event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all protocol device operation event of the core"

class ProtocolDeviceOperationEvent(ProtocolDeviceEvent):
    """
        class contained all basic information/functionality of all protocol device operation event of the core:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ProtocolDeviceEvent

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

                targetProtocolDeviceProtocolName: str
                targetProtocolDeviceFirmwareVersion: str

                protocolDeviceAction: str
                protocolDeviceAttributeName: str
                protocolDeviceOldValue: str
                protocolDeviceNewValue: str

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
                    targetId: id of the target protocol device concerned by the operation (int)
                    targetClassUuid: uuid of the protocol device concerned by the operation (str)
                    targetClassName: class name of the protocol device concerned by the operation (str)
                    targetClassId: class id of the protocol device concerned by the operation (int)
                    targetClassCode: class code of the protocol device concerned by the operation (int)

                target protocol device information:
                    targetProtocolDeviceProtocolName: protocolDeviceProtocolName of the target protocol device (str)
                    targetProtocolDeviceFirmwareVersion: protocolDeviceFirmwareVersion of the target protocol device (str)

                protocol device operation information:
                    protocolDeviceAction: protocol device operation performed (str: rename, changeType, changeDimensions)
                    protocolDeviceAttributeName: name of the attribute of the protocol device concerned by the operation (str("": no attribute))
                    protocolDeviceOldValue: text of the value of the attribute before the operation (str)
                    protocolDeviceNewValue: text of the value of the attribute after the operation (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProtocolDeviceOperationEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProtocolDeviceOperationEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProtocolDeviceOperationEvent)

                check methods:
                    check_protocolDeviceAction_conformity: method used for check the conformity of the protocolDeviceAction attribute (return: bool)
                    check_protocolDeviceAttributeName_conformity: method used for check the conformity of the protocolDeviceAttributeName attribute (return: bool)
                    check_protocolDeviceOldValue_conformity: method used for check the conformity of the protocolDeviceOldValue attribute (return: bool)
                    check_protocolDeviceNewValue_conformity: method used for check the conformity of the protocolDeviceNewValue attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, protocolDeviceAction: str = "", protocolDeviceAttributeName: str = "", protocolDeviceOldValue: str = "", protocolDeviceNewValue: str = "", targetProtocolDeviceProtocolName: str = "", targetProtocolDeviceFirmwareVersion: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "protocolDeviceOperationEvent", event: str = "protocol device operation event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ProtocolDeviceOperationEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProtocolDeviceOperationEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ProtocolDeviceEvent.__init__(self,
                                         targetProtocolDeviceProtocolName=targetProtocolDeviceProtocolName,
                                         targetProtocolDeviceFirmwareVersion=targetProtocolDeviceFirmwareVersion,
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

            if self.check_attribute_type_conformity(protocolDeviceAction, str):
                if self.check_attribute_type_conformity(protocolDeviceAttributeName, str):
                    if self.check_attribute_type_conformity(protocolDeviceOldValue, str):
                        if self.check_attribute_type_conformity(protocolDeviceNewValue, str):
                            self._protocolDeviceAction = protocolDeviceAction
                            self._protocolDeviceAttributeName = protocolDeviceAttributeName
                            self._protocolDeviceOldValue = protocolDeviceOldValue
                            self._protocolDeviceNewValue = protocolDeviceNewValue
                        else:
                            raise TypeError("protocolDeviceNewValue must be str")
                    else:
                        raise TypeError("protocolDeviceOldValue must be str")
                else:
                    raise TypeError("protocolDeviceAttributeName must be str")
            else:
                raise TypeError("protocolDeviceAction must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def protocolDeviceAction(self):
        return self._protocolDeviceAction

    @protocolDeviceAction.setter
    def protocolDeviceAction(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._protocolDeviceAction = value
                self.update_update_informations()
            else:
                raise TypeError("protocolDeviceAction must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolDeviceAttributeName(self):
        return self._protocolDeviceAttributeName

    @protocolDeviceAttributeName.setter
    def protocolDeviceAttributeName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._protocolDeviceAttributeName = value
                self.update_update_informations()
            else:
                raise TypeError("protocolDeviceAttributeName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolDeviceOldValue(self):
        return self._protocolDeviceOldValue

    @protocolDeviceOldValue.setter
    def protocolDeviceOldValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._protocolDeviceOldValue = value
                self.update_update_informations()
            else:
                raise TypeError("protocolDeviceOldValue must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolDeviceNewValue(self):
        return self._protocolDeviceNewValue

    @protocolDeviceNewValue.setter
    def protocolDeviceNewValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._protocolDeviceNewValue = value
                self.update_update_informations()
            else:
                raise TypeError("protocolDeviceNewValue must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_protocolDeviceAction_conformity(self):
        """
            method used for check the protocolDeviceAction attribute conformity

                return:
                    bool
        """
        protocolDeviceActionIsConform = False

        if self.check_attribute_type_conformity(self.protocolDeviceAction, str):
            protocolDeviceActionIsConform = True

        return protocolDeviceActionIsConform

    def check_protocolDeviceAttributeName_conformity(self):
        """
            method used for check the protocolDeviceAttributeName attribute conformity

                return:
                    bool
        """
        protocolDeviceAttributeNameIsConform = False

        if self.check_attribute_type_conformity(self.protocolDeviceAttributeName, str):
            protocolDeviceAttributeNameIsConform = True

        return protocolDeviceAttributeNameIsConform

    def check_protocolDeviceOldValue_conformity(self):
        """
            method used for check the protocolDeviceOldValue attribute conformity

                return:
                    bool
        """
        protocolDeviceOldValueIsConform = False

        if self.check_attribute_type_conformity(self.protocolDeviceOldValue, str):
            protocolDeviceOldValueIsConform = True

        return protocolDeviceOldValueIsConform

    def check_protocolDeviceNewValue_conformity(self):
        """
            method used for check the protocolDeviceNewValue attribute conformity

                return:
                    bool
        """
        protocolDeviceNewValueIsConform = False

        if self.check_attribute_type_conformity(self.protocolDeviceNewValue, str):
            protocolDeviceNewValueIsConform = True

        return protocolDeviceNewValueIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ProtocolDeviceEvent.check_attributes_conformity(self):
            if (self.check_protocolDeviceAction_conformity()
                    and self.check_protocolDeviceAttributeName_conformity()
                    and self.check_protocolDeviceOldValue_conformity()
                    and self.check_protocolDeviceNewValue_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "protocolDeviceAction":
                        self.protocolDeviceAction = updateData[key]
                        success = True

                    elif key == "protocolDeviceAttributeName":
                        self.protocolDeviceAttributeName = updateData[key]
                        success = True

                    elif key == "protocolDeviceOldValue":
                        self.protocolDeviceOldValue = updateData[key]
                        success = True

                    elif key == "protocolDeviceNewValue":
                        self.protocolDeviceNewValue = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ProtocolDeviceEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = ProtocolDeviceEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'protocolDeviceAction': self.protocolDeviceAction,
                    'protocolDeviceAttributeName': self.protocolDeviceAttributeName,
                    'protocolDeviceOldValue': self.protocolDeviceOldValue,
                    'protocolDeviceNewValue': self.protocolDeviceNewValue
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
                    self.protocolDeviceAction = data['protocolDeviceAction']
                    self.protocolDeviceAttributeName = data['protocolDeviceAttributeName']
                    self.protocolDeviceOldValue = data['protocolDeviceOldValue']
                    self.protocolDeviceNewValue = data['protocolDeviceNewValue']

                    if ProtocolDeviceEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{ProtocolDeviceEvent.__str__(self)}\
                protocolDeviceAction: {self.protocolDeviceAction}\n\
                protocolDeviceAttributeName: {self.protocolDeviceAttributeName}\n\
                protocolDeviceOldValue: {self.protocolDeviceOldValue}\n\
                protocolDeviceNewValue: {self.protocolDeviceNewValue}\n")
        else:
            return NOT_CONFORM_TEXT