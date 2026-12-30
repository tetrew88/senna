"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.placeEvents.placeEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of place operation event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all place operation event of the core"

class PlaceOperationEvent(PlaceEvent):
    """
        class contained all basic information/functionality of all place operation event of the core:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                PlaceEvent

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

                targetPlaceName: str
                targetPlaceType: str

                placeAction: str
                placeAttributeName: str
                placeOldValue: str
                placeNewValue: str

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
                    targetId: id of the target place concerned by the operation (int)
                    targetClassUuid: uuid of the place concerned by the operation (str)
                    targetClassName: class name of the place concerned by the operation (str)
                    targetClassId: class id of the place concerned by the operation (int)
                    targetClassCode: class code of the place concerned by the operation (int)

                target place information:
                    targetPlaceName: placeName of the target place (str)
                    targetPlaceType: placeType of the target place (str)

                place operation information:
                    placeAction: place operation performed (str: rename, changeType, changeDimensions)
                    placeAttributeName: name of the attribute of the place concerned by the operation (str("": no attribute))
                    placeOldValue: text of the value of the attribute before the operation (str)
                    placeNewValue: text of the value of the attribute after the operation (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PlaceOperationEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PlaceOperationEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PlaceOperationEvent)

                check methods:
                    check_placeAction_conformity: method used for check the conformity of the placeAction attribute (return: bool)
                    check_placeAttributeName_conformity: method used for check the conformity of the placeAttributeName attribute (return: bool)
                    check_placeOldValue_conformity: method used for check the conformity of the placeOldValue attribute (return: bool)
                    check_placeNewValue_conformity: method used for check the conformity of the placeNewValue attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, placeAction: str = "", placeAttributeName: str = "", placeOldValue: str = "", placeNewValue: str = "", targetPlaceName: str = "", targetPlaceType: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "placeOperationEvent", event: str = "place operation event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "PlaceOperationEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PlaceOperationEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            PlaceEvent.__init__(self,
                                targetPlaceName=targetPlaceName,
                                targetPlaceType=targetPlaceType,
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

            if self.check_attribute_type_conformity(placeAction, str):
                if self.check_attribute_type_conformity(placeAttributeName, str):
                    if self.check_attribute_type_conformity(placeOldValue, str):
                        if self.check_attribute_type_conformity(placeNewValue, str):
                            self._placeAction = placeAction
                            self._placeAttributeName = placeAttributeName
                            self._placeOldValue = placeOldValue
                            self._placeNewValue = placeNewValue
                        else:
                            raise TypeError("placeNewValue must be str")
                    else:
                        raise TypeError("placeOldValue must be str")
                else:
                    raise TypeError("placeAttributeName must be str")
            else:
                raise TypeError("placeAction must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def placeAction(self):
        return self._placeAction

    @placeAction.setter
    def placeAction(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._placeAction = value
                self.update_update_informations()
            else:
                raise TypeError("placeAction must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeAttributeName(self):
        return self._placeAttributeName

    @placeAttributeName.setter
    def placeAttributeName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._placeAttributeName = value
                self.update_update_informations()
            else:
                raise TypeError("placeAttributeName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeOldValue(self):
        return self._placeOldValue

    @placeOldValue.setter
    def placeOldValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._placeOldValue = value
                self.update_update_informations()
            else:
                raise TypeError("placeOldValue must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeNewValue(self):
        return self._placeNewValue

    @placeNewValue.setter
    def placeNewValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._placeNewValue = value
                self.update_update_informations()
            else:
                raise TypeError("placeNewValue must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_placeAction_conformity(self):
        """
            method used for check the placeAction attribute conformity

                return:
                    bool
        """
        placeActionIsConform = False

        if self.check_attribute_type_conformity(self.placeAction, str):
            placeActionIsConform = True

        return placeActionIsConform

    def check_placeAttributeName_conformity(self):
        """
            method used for check the placeAttributeName attribute conformity

                return:
                    bool
        """
        placeAttributeNameIsConform = False

        if self.check_attribute_type_conformity(self.placeAttributeName, str):
            placeAttributeNameIsConform = True

        return placeAttributeNameIsConform

    def check_placeOldValue_conformity(self):
        """
            method used for check the placeOldValue attribute conformity

                return:
                    bool
        """
        placeOldValueIsConform = False

        if self.check_attribute_type_conformity(self.placeOldValue, str):
            placeOldValueIsConform = True

        return placeOldValueIsConform

    def check_placeNewValue_conformity(self):
        """
            method used for check the placeNewValue attribute conformity

                return:
                    bool
        """
        placeNewValueIsConform = False

        if self.check_attribute_type_conformity(self.placeNewValue, str):
            placeNewValueIsConform = True

        return placeNewValueIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if PlaceEvent.check_attributes_conformity(self):
            if (self.check_placeAction_conformity()
                    and self.check_placeAttributeName_conformity()
                    and self.check_placeOldValue_conformity()
                    and self.check_placeNewValue_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "placeAction":
                        self.placeAction = updateData[key]
                        success = True

                    elif key == "placeAttributeName":
                        self.placeAttributeName = updateData[key]
                        success = True

                    elif key == "placeOldValue":
                        self.placeOldValue = updateData[key]
                        success = True

                    elif key == "placeNewValue":
                        self.placeNewValue = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if PlaceEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = PlaceEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'placeAction': self.placeAction,
                    'placeAttributeName': self.placeAttributeName,
                    'placeOldValue': self.placeOldValue,
                    'placeNewValue': self.placeNewValue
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
                    self.placeAction = data['placeAction']
                    self.placeAttributeName = data['placeAttributeName']
                    self.placeOldValue = data['placeOldValue']
                    self.placeNewValue = data['placeNewValue']

                    if PlaceEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{PlaceEvent.__str__(self)}\
                placeAction: {self.placeAction}\n\
                placeAttributeName: {self.placeAttributeName}\n\
                placeOldValue: {self.placeOldValue}\n\
                placeNewValue: {self.placeNewValue}\n")
        else:
            return NOT_CONFORM_TEXT