"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.interfaces.graphicInterfaces.shortcut import *

"""basic values"""
BASIC_DESCRIPTION = "instance of shortcut event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all shortcut event of the core"

class ShortcutEvent(ClassEvent):
    """
        class contained all basic information/functionality of all shortcut event of the core:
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

                targetShortcutTitle: str
                targetShortcutPosition: int
                targetShortcutKind: str
                targetShortcutOwner: str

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
                    targetId: id of the target shortcut instance (int)
                    targetClassUuid: uuid of the target shortcut instance (str)
                    targetClassName: class name of the target shortcut instance (str)
                    targetClassId: class id of the target shortcut instance (int)
                    targetClassCode: class code of the target shortcut instance (int)

                target shortcut information:
                    targetShortcutTitle: shortcutTitle of the target shortcut (str)
                    targetShortcutPosition: shortcutPosition of the target shortcut: its place in the bar, 0 for the first one (int)
                    targetShortcutKind: shortcutKind of the target shortcut (str: page, application, scenario, action)
                    targetShortcutOwner: shortcutOwner of the target shortcut: name of the user who chose it (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ShortcutEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ShortcutEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ShortcutEvent)

                check methods:
                    check_targetShortcutTitle_conformity: method used for check the conformity of the targetShortcutTitle attribute (return: bool)
                    check_targetShortcutPosition_conformity: method used for check the conformity of the targetShortcutPosition attribute (return: bool)
                    check_targetShortcutKind_conformity: method used for check the conformity of the targetShortcutKind attribute (return: bool)
                    check_targetShortcutOwner_conformity: method used for check the conformity of the targetShortcutOwner attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and shortcut information from a Shortcut instance, refuse other instance (return: bool)
                    set_target_from_shortcut: method used for set target class and shortcut information from a Shortcut instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetShortcutTitle: str = "", targetShortcutPosition: int = 0, targetShortcutKind: str = "", targetShortcutOwner: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "shortcutEvent", event: str = "shortcut event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ShortcutEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ShortcutEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetShortcutTitle, str):
                if self.check_attribute_type_conformity(targetShortcutPosition, int):
                    if self.check_attribute_type_conformity(targetShortcutKind, str):
                        if self.check_attribute_type_conformity(targetShortcutOwner, str):
                            self._targetShortcutTitle = targetShortcutTitle
                            self._targetShortcutPosition = targetShortcutPosition
                            self._targetShortcutKind = targetShortcutKind
                            self._targetShortcutOwner = targetShortcutOwner
                        else:
                            raise TypeError("targetShortcutOwner must be str")
                    else:
                        raise TypeError("targetShortcutKind must be str")
                else:
                    raise TypeError("targetShortcutPosition must be int")
            else:
                raise TypeError("targetShortcutTitle must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetShortcutTitle(self):
        return self._targetShortcutTitle

    @targetShortcutTitle.setter
    def targetShortcutTitle(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetShortcutTitle = value
                self.update_update_informations()
            else:
                raise TypeError("targetShortcutTitle must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetShortcutPosition(self):
        return self._targetShortcutPosition

    @targetShortcutPosition.setter
    def targetShortcutPosition(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetShortcutPosition = value
                self.update_update_informations()
            else:
                raise TypeError("targetShortcutPosition must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetShortcutKind(self):
        return self._targetShortcutKind

    @targetShortcutKind.setter
    def targetShortcutKind(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetShortcutKind = value
                self.update_update_informations()
            else:
                raise TypeError("targetShortcutKind must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetShortcutOwner(self):
        return self._targetShortcutOwner

    @targetShortcutOwner.setter
    def targetShortcutOwner(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetShortcutOwner = value
                self.update_update_informations()
            else:
                raise TypeError("targetShortcutOwner must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetShortcutTitle_conformity(self):
        """
            method used for check the targetShortcutTitle attribute conformity

                return:
                    bool
        """
        targetShortcutTitleIsConform = False

        if self.check_attribute_type_conformity(self.targetShortcutTitle, str):
            targetShortcutTitleIsConform = True

        return targetShortcutTitleIsConform

    def check_targetShortcutPosition_conformity(self):
        """
            method used for check the targetShortcutPosition attribute conformity

                return:
                    bool
        """
        targetShortcutPositionIsConform = False

        if self.check_attribute_type_conformity(self.targetShortcutPosition, int):
            targetShortcutPositionIsConform = True

        return targetShortcutPositionIsConform

    def check_targetShortcutKind_conformity(self):
        """
            method used for check the targetShortcutKind attribute conformity

                return:
                    bool
        """
        targetShortcutKindIsConform = False

        if self.check_attribute_type_conformity(self.targetShortcutKind, str):
            targetShortcutKindIsConform = True

        return targetShortcutKindIsConform

    def check_targetShortcutOwner_conformity(self):
        """
            method used for check the targetShortcutOwner attribute conformity

                return:
                    bool
        """
        targetShortcutOwnerIsConform = False

        if self.check_attribute_type_conformity(self.targetShortcutOwner, str):
            targetShortcutOwnerIsConform = True

        return targetShortcutOwnerIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetShortcutTitle_conformity()
                    and self.check_targetShortcutPosition_conformity()
                    and self.check_targetShortcutKind_conformity()
                    and self.check_targetShortcutOwner_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: Shortcut):
        """
            method used for set target class and shortcut information from a Shortcut instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Shortcut):
                if self.set_target_from_shortcut(instance):
                    success = True

        return success

    def set_target_from_shortcut(self, targetShortcut: Shortcut):
        """
            method used for set target class and shortcut information from a Shortcut instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetShortcut, Shortcut):
                if targetShortcut.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetShortcut):
                        self.targetShortcutTitle = targetShortcut.shortcutTitle
                        self.targetShortcutPosition = targetShortcut.shortcutPosition
                        self.targetShortcutKind = targetShortcut.shortcutKind
                        self.targetShortcutOwner = targetShortcut.shortcutOwner
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetShortcutTitle":
                        self.targetShortcutTitle = updateData[key]
                        success = True

                    elif key == "targetShortcutPosition":
                        self.targetShortcutPosition = updateData[key]
                        success = True

                    elif key == "targetShortcutKind":
                        self.targetShortcutKind = updateData[key]
                        success = True

                    elif key == "targetShortcutOwner":
                        self.targetShortcutOwner = updateData[key]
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
                    'targetShortcutTitle': self.targetShortcutTitle,
                    'targetShortcutPosition': self.targetShortcutPosition,
                    'targetShortcutKind': self.targetShortcutKind,
                    'targetShortcutOwner': self.targetShortcutOwner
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
                    self.targetShortcutTitle = data['targetShortcutTitle']
                    self.targetShortcutPosition = data['targetShortcutPosition']
                    self.targetShortcutKind = data['targetShortcutKind']
                    self.targetShortcutOwner = data['targetShortcutOwner']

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
                targetShortcutTitle: {self.targetShortcutTitle}\n\
                targetShortcutPosition: {self.targetShortcutPosition}\n\
                targetShortcutKind: {self.targetShortcutKind}\n\
                targetShortcutOwner: {self.targetShortcutOwner}\n")
        else:
            return NOT_CONFORM_TEXT
