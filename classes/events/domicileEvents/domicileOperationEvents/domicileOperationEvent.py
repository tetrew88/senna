"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.domicileEvents.domicileEvent import *
from classes.homeAutomation.domiciles.places.place import *

"""basic values"""
BASIC_DESCRIPTION = "instance of domicile operation event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all domicile operation event of the core"

class DomicileOperationEvent(DomicileEvent):
    """
        class contained all basic information/functionality of all domicile operation event of the core:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                DomicileEvent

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

                targetDomicileName: str
                targetDomicileStatus: str

                domicileAction: str
                domicileAttributeName: str
                domicileOldValue: str
                domicileNewValue: str
                domicilePlaceId: str
                domicilePlaceName: str
                domicilePlaceType: str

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
                    targetId: id of the target domicile concerned by the operation (int)
                    targetClassUuid: uuid of the domicile concerned by the operation (str)
                    targetClassName: class name of the domicile concerned by the operation (str)
                    targetClassId: class id of the domicile concerned by the operation (int)
                    targetClassCode: class code of the domicile concerned by the operation (int)

                target domicile information:
                    targetDomicileName: domicileName of the target domicile (str)
                    targetDomicileStatus: domicileStatus of the target domicile (str)

                domicile operation information:
                    domicileAction: domicile operation performed (str: changeStatus, rename, addPlace)
                    domicileAttributeName: name of the attribute of the domicile concerned by the operation (str("": no attribute))
                    domicileOldValue: text of the value of the attribute before the operation (str)
                    domicileNewValue: text of the value of the attribute after the operation (str)
                    domicilePlaceId: placeId of the place concerned by the operation (str("": no place))
                    domicilePlaceName: placeName of the place concerned by the operation (str)
                    domicilePlaceType: placeType of the place concerned by the operation (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: DomicileOperationEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: DomicileOperationEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: DomicileOperationEvent)

                check methods:
                    check_domicileAction_conformity: method used for check the conformity of the domicileAction attribute (return: bool)
                    check_domicileAttributeName_conformity: method used for check the conformity of the domicileAttributeName attribute (return: bool)
                    check_domicileOldValue_conformity: method used for check the conformity of the domicileOldValue attribute (return: bool)
                    check_domicileNewValue_conformity: method used for check the conformity of the domicileNewValue attribute (return: bool)
                    check_domicilePlaceId_conformity: method used for check the conformity of the domicilePlaceId attribute (return: bool)
                    check_domicilePlaceName_conformity: method used for check the conformity of the domicilePlaceName attribute (return: bool)
                    check_domicilePlaceType_conformity: method used for check the conformity of the domicilePlaceType attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_place_from_instance: method used for set the place information from a Place instance, refuse other instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, domicileAction: str = "", domicileAttributeName: str = "", domicileOldValue: str = "", domicileNewValue: str = "", domicilePlaceId: str = "", domicilePlaceName: str = "", domicilePlaceType: str = "", targetDomicileName: str = "", targetDomicileStatus: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "domicileOperationEvent", event: str = "domicile operation event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "DomicileOperationEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "DomicileOperationEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            DomicileEvent.__init__(self,
                                   targetDomicileName=targetDomicileName,
                                   targetDomicileStatus=targetDomicileStatus,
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

            if self.check_attribute_type_conformity(domicileAction, str):
                if self.check_attribute_type_conformity(domicileAttributeName, str):
                    if self.check_attribute_type_conformity(domicileOldValue, str):
                        if self.check_attribute_type_conformity(domicileNewValue, str):
                            if self.check_attribute_type_conformity(domicilePlaceId, str):
                                if self.check_attribute_type_conformity(domicilePlaceName, str):
                                    if self.check_attribute_type_conformity(domicilePlaceType, str):
                                        self._domicileAction = domicileAction
                                        self._domicileAttributeName = domicileAttributeName
                                        self._domicileOldValue = domicileOldValue
                                        self._domicileNewValue = domicileNewValue
                                        self._domicilePlaceId = domicilePlaceId
                                        self._domicilePlaceName = domicilePlaceName
                                        self._domicilePlaceType = domicilePlaceType
                                    else:
                                        raise TypeError("domicilePlaceType must be str")
                                else:
                                    raise TypeError("domicilePlaceName must be str")
                            else:
                                raise TypeError("domicilePlaceId must be str")
                        else:
                            raise TypeError("domicileNewValue must be str")
                    else:
                        raise TypeError("domicileOldValue must be str")
                else:
                    raise TypeError("domicileAttributeName must be str")
            else:
                raise TypeError("domicileAction must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def domicileAction(self):
        return self._domicileAction

    @domicileAction.setter
    def domicileAction(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._domicileAction = value
                self.update_update_informations()
            else:
                raise TypeError("domicileAction must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicileAttributeName(self):
        return self._domicileAttributeName

    @domicileAttributeName.setter
    def domicileAttributeName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._domicileAttributeName = value
                self.update_update_informations()
            else:
                raise TypeError("domicileAttributeName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicileOldValue(self):
        return self._domicileOldValue

    @domicileOldValue.setter
    def domicileOldValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._domicileOldValue = value
                self.update_update_informations()
            else:
                raise TypeError("domicileOldValue must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicileNewValue(self):
        return self._domicileNewValue

    @domicileNewValue.setter
    def domicileNewValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._domicileNewValue = value
                self.update_update_informations()
            else:
                raise TypeError("domicileNewValue must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicilePlaceId(self):
        return self._domicilePlaceId

    @domicilePlaceId.setter
    def domicilePlaceId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._domicilePlaceId = value
                self.update_update_informations()
            else:
                raise TypeError("domicilePlaceId must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicilePlaceName(self):
        return self._domicilePlaceName

    @domicilePlaceName.setter
    def domicilePlaceName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._domicilePlaceName = value
                self.update_update_informations()
            else:
                raise TypeError("domicilePlaceName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicilePlaceType(self):
        return self._domicilePlaceType

    @domicilePlaceType.setter
    def domicilePlaceType(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._domicilePlaceType = value
                self.update_update_informations()
            else:
                raise TypeError("domicilePlaceType must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_domicileAction_conformity(self):
        """
            method used for check the domicileAction attribute conformity

                return:
                    bool
        """
        domicileActionIsConform = False

        if self.check_attribute_type_conformity(self.domicileAction, str):
            domicileActionIsConform = True

        return domicileActionIsConform

    def check_domicileAttributeName_conformity(self):
        """
            method used for check the domicileAttributeName attribute conformity

                return:
                    bool
        """
        domicileAttributeNameIsConform = False

        if self.check_attribute_type_conformity(self.domicileAttributeName, str):
            domicileAttributeNameIsConform = True

        return domicileAttributeNameIsConform

    def check_domicileOldValue_conformity(self):
        """
            method used for check the domicileOldValue attribute conformity

                return:
                    bool
        """
        domicileOldValueIsConform = False

        if self.check_attribute_type_conformity(self.domicileOldValue, str):
            domicileOldValueIsConform = True

        return domicileOldValueIsConform

    def check_domicileNewValue_conformity(self):
        """
            method used for check the domicileNewValue attribute conformity

                return:
                    bool
        """
        domicileNewValueIsConform = False

        if self.check_attribute_type_conformity(self.domicileNewValue, str):
            domicileNewValueIsConform = True

        return domicileNewValueIsConform

    def check_domicilePlaceId_conformity(self):
        """
            method used for check the domicilePlaceId attribute conformity

                return:
                    bool
        """
        domicilePlaceIdIsConform = False

        if self.check_attribute_type_conformity(self.domicilePlaceId, str):
            domicilePlaceIdIsConform = True

        return domicilePlaceIdIsConform

    def check_domicilePlaceName_conformity(self):
        """
            method used for check the domicilePlaceName attribute conformity

                return:
                    bool
        """
        domicilePlaceNameIsConform = False

        if self.check_attribute_type_conformity(self.domicilePlaceName, str):
            domicilePlaceNameIsConform = True

        return domicilePlaceNameIsConform

    def check_domicilePlaceType_conformity(self):
        """
            method used for check the domicilePlaceType attribute conformity

                return:
                    bool
        """
        domicilePlaceTypeIsConform = False

        if self.check_attribute_type_conformity(self.domicilePlaceType, str):
            domicilePlaceTypeIsConform = True

        return domicilePlaceTypeIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if DomicileEvent.check_attributes_conformity(self):
            if (self.check_domicileAction_conformity()
                    and self.check_domicileAttributeName_conformity()
                    and self.check_domicileOldValue_conformity()
                    and self.check_domicileNewValue_conformity()
                    and self.check_domicilePlaceId_conformity()
                    and self.check_domicilePlaceName_conformity()
                    and self.check_domicilePlaceType_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_place_from_instance(self, place: Place):
        """
            method used for set the place information from a Place instance (Room, Exterior, ...)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(place, Place):
                if place.check_conformity():
                    self.domicilePlaceId = place.placeId
                    self.domicilePlaceName = place.placeName
                    self.domicilePlaceType = place.placeType
                    success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "domicileAction":
                        self.domicileAction = updateData[key]
                        success = True

                    elif key == "domicileAttributeName":
                        self.domicileAttributeName = updateData[key]
                        success = True

                    elif key == "domicileOldValue":
                        self.domicileOldValue = updateData[key]
                        success = True

                    elif key == "domicileNewValue":
                        self.domicileNewValue = updateData[key]
                        success = True

                    elif key == "domicilePlaceId":
                        self.domicilePlaceId = updateData[key]
                        success = True

                    elif key == "domicilePlaceName":
                        self.domicilePlaceName = updateData[key]
                        success = True

                    elif key == "domicilePlaceType":
                        self.domicilePlaceType = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if DomicileEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = DomicileEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'domicileAction': self.domicileAction,
                    'domicileAttributeName': self.domicileAttributeName,
                    'domicileOldValue': self.domicileOldValue,
                    'domicileNewValue': self.domicileNewValue,
                    'domicilePlaceId': self.domicilePlaceId,
                    'domicilePlaceName': self.domicilePlaceName,
                    'domicilePlaceType': self.domicilePlaceType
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
                    self.domicileAction = data['domicileAction']
                    self.domicileAttributeName = data['domicileAttributeName']
                    self.domicileOldValue = data['domicileOldValue']
                    self.domicileNewValue = data['domicileNewValue']
                    self.domicilePlaceId = data['domicilePlaceId']
                    self.domicilePlaceName = data['domicilePlaceName']
                    self.domicilePlaceType = data['domicilePlaceType']

                    if DomicileEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{DomicileEvent.__str__(self)}\
                domicileAction: {self.domicileAction}\n\
                domicileAttributeName: {self.domicileAttributeName}\n\
                domicileOldValue: {self.domicileOldValue}\n\
                domicileNewValue: {self.domicileNewValue}\n\
                domicilePlaceId: {self.domicilePlaceId}\n\
                domicilePlaceName: {self.domicilePlaceName}\n\
                domicilePlaceType: {self.domicilePlaceType}\n")
        else:
            return NOT_CONFORM_TEXT