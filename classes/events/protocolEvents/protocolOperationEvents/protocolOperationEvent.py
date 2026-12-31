"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.protocolEvents.protocolEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of protocol operation event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all protocol operation event of the core"

class ProtocolOperationEvent(ProtocolEvent):
    """
        class contained all basic information/functionality of all protocol operation event of the core:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ProtocolEvent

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

                targetProtocolName: str
                targetProtocolStatus: str

                protocolAction: str
                protocolAttributeName: str
                protocolOldValue: str
                protocolNewValue: str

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
                    targetId: id of the target protocol concerned by the operation (int)
                    targetClassUuid: uuid of the protocol concerned by the operation (str)
                    targetClassName: class name of the protocol concerned by the operation (str)
                    targetClassId: class id of the protocol concerned by the operation (int)
                    targetClassCode: class code of the protocol concerned by the operation (int)

                target protocol information:
                    targetProtocolName: protocolName of the target protocol (str)
                    targetProtocolStatus: protocolStatus of the target protocol (str)

                protocol operation information:
                    protocolAction: protocol operation performed (str: rename, changeType, changeDimensions)
                    protocolAttributeName: name of the attribute of the protocol concerned by the operation (str("": no attribute))
                    protocolOldValue: text of the value of the attribute before the operation (str)
                    protocolNewValue: text of the value of the attribute after the operation (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProtocolOperationEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProtocolOperationEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProtocolOperationEvent)

                check methods:
                    check_protocolAction_conformity: method used for check the conformity of the protocolAction attribute (return: bool)
                    check_protocolAttributeName_conformity: method used for check the conformity of the protocolAttributeName attribute (return: bool)
                    check_protocolOldValue_conformity: method used for check the conformity of the protocolOldValue attribute (return: bool)
                    check_protocolNewValue_conformity: method used for check the conformity of the protocolNewValue attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, protocolAction: str = "", protocolAttributeName: str = "", protocolOldValue: str = "", protocolNewValue: str = "", targetProtocolName: str = "", targetProtocolStatus: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "protocolOperationEvent", event: str = "protocol operation event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ProtocolOperationEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProtocolOperationEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ProtocolEvent.__init__(self,
                                   targetProtocolName=targetProtocolName,
                                   targetProtocolStatus=targetProtocolStatus,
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

            if self.check_attribute_type_conformity(protocolAction, str):
                if self.check_attribute_type_conformity(protocolAttributeName, str):
                    if self.check_attribute_type_conformity(protocolOldValue, str):
                        if self.check_attribute_type_conformity(protocolNewValue, str):
                            self._protocolAction = protocolAction
                            self._protocolAttributeName = protocolAttributeName
                            self._protocolOldValue = protocolOldValue
                            self._protocolNewValue = protocolNewValue
                        else:
                            raise TypeError("protocolNewValue must be str")
                    else:
                        raise TypeError("protocolOldValue must be str")
                else:
                    raise TypeError("protocolAttributeName must be str")
            else:
                raise TypeError("protocolAction must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def protocolAction(self):
        return self._protocolAction

    @protocolAction.setter
    def protocolAction(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._protocolAction = value
                self.update_update_informations()
            else:
                raise TypeError("protocolAction must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolAttributeName(self):
        return self._protocolAttributeName

    @protocolAttributeName.setter
    def protocolAttributeName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._protocolAttributeName = value
                self.update_update_informations()
            else:
                raise TypeError("protocolAttributeName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolOldValue(self):
        return self._protocolOldValue

    @protocolOldValue.setter
    def protocolOldValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._protocolOldValue = value
                self.update_update_informations()
            else:
                raise TypeError("protocolOldValue must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolNewValue(self):
        return self._protocolNewValue

    @protocolNewValue.setter
    def protocolNewValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._protocolNewValue = value
                self.update_update_informations()
            else:
                raise TypeError("protocolNewValue must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_protocolAction_conformity(self):
        """
            method used for check the protocolAction attribute conformity

                return:
                    bool
        """
        protocolActionIsConform = False

        if self.check_attribute_type_conformity(self.protocolAction, str):
            protocolActionIsConform = True

        return protocolActionIsConform

    def check_protocolAttributeName_conformity(self):
        """
            method used for check the protocolAttributeName attribute conformity

                return:
                    bool
        """
        protocolAttributeNameIsConform = False

        if self.check_attribute_type_conformity(self.protocolAttributeName, str):
            protocolAttributeNameIsConform = True

        return protocolAttributeNameIsConform

    def check_protocolOldValue_conformity(self):
        """
            method used for check the protocolOldValue attribute conformity

                return:
                    bool
        """
        protocolOldValueIsConform = False

        if self.check_attribute_type_conformity(self.protocolOldValue, str):
            protocolOldValueIsConform = True

        return protocolOldValueIsConform

    def check_protocolNewValue_conformity(self):
        """
            method used for check the protocolNewValue attribute conformity

                return:
                    bool
        """
        protocolNewValueIsConform = False

        if self.check_attribute_type_conformity(self.protocolNewValue, str):
            protocolNewValueIsConform = True

        return protocolNewValueIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ProtocolEvent.check_attributes_conformity(self):
            if (self.check_protocolAction_conformity()
                    and self.check_protocolAttributeName_conformity()
                    and self.check_protocolOldValue_conformity()
                    and self.check_protocolNewValue_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "protocolAction":
                        self.protocolAction = updateData[key]
                        success = True

                    elif key == "protocolAttributeName":
                        self.protocolAttributeName = updateData[key]
                        success = True

                    elif key == "protocolOldValue":
                        self.protocolOldValue = updateData[key]
                        success = True

                    elif key == "protocolNewValue":
                        self.protocolNewValue = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ProtocolEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = ProtocolEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'protocolAction': self.protocolAction,
                    'protocolAttributeName': self.protocolAttributeName,
                    'protocolOldValue': self.protocolOldValue,
                    'protocolNewValue': self.protocolNewValue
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
                    self.protocolAction = data['protocolAction']
                    self.protocolAttributeName = data['protocolAttributeName']
                    self.protocolOldValue = data['protocolOldValue']
                    self.protocolNewValue = data['protocolNewValue']

                    if ProtocolEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{ProtocolEvent.__str__(self)}\
                protocolAction: {self.protocolAction}\n\
                protocolAttributeName: {self.protocolAttributeName}\n\
                protocolOldValue: {self.protocolOldValue}\n\
                protocolNewValue: {self.protocolNewValue}\n")
        else:
            return NOT_CONFORM_TEXT