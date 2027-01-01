"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.notifications.notification import *

"""basic values"""
BASIC_DESCRIPTION = "instance of notification event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all notification event of the core"

class NotificationEvent(ClassEvent):
    """
        class contained all basic information/functionality of all notification event of the core:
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

                targetNotificationTitle: str
                targetNotificationCount: int
                targetNotificationLevel: str
                targetNotificationSender: str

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
                    targetId: id of the target notification instance (int)
                    targetClassUuid: uuid of the target notification instance (str)
                    targetClassName: class name of the target notification instance (str)
                    targetClassId: class id of the target notification instance (int)
                    targetClassCode: class code of the target notification instance (int)

                target notification information:
                    targetNotificationTitle: notificationTitle of the target notification (str)
                    targetNotificationCount: notificationCount of the target notification: number of times that it was sent (int)
                    targetNotificationLevel: notificationLevel of the target notification (str: information, good, warning, error)
                    targetNotificationSender: notificationSender of the target notification: program or notification which sent it (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NotificationEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NotificationEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NotificationEvent)

                check methods:
                    check_targetNotificationTitle_conformity: method used for check the conformity of the targetNotificationTitle attribute (return: bool)
                    check_targetNotificationCount_conformity: method used for check the conformity of the targetNotificationCount attribute (return: bool)
                    check_targetNotificationLevel_conformity: method used for check the conformity of the targetNotificationLevel attribute (return: bool)
                    check_targetNotificationSender_conformity: method used for check the conformity of the targetNotificationSender attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and notification information from a Notification instance, refuse other instance (return: bool)
                    set_target_from_notification: method used for set target class and notification information from a Notification instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetNotificationTitle: str = "", targetNotificationCount: int = 0, targetNotificationLevel: str = "", targetNotificationSender: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "notificationEvent", event: str = "notification event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "NotificationEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NotificationEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetNotificationTitle, str):
                if self.check_attribute_type_conformity(targetNotificationCount, int):
                    if self.check_attribute_type_conformity(targetNotificationLevel, str):
                        if self.check_attribute_type_conformity(targetNotificationSender, str):
                            self._targetNotificationTitle = targetNotificationTitle
                            self._targetNotificationCount = targetNotificationCount
                            self._targetNotificationLevel = targetNotificationLevel
                            self._targetNotificationSender = targetNotificationSender
                        else:
                            raise TypeError("targetNotificationSender must be str")
                    else:
                        raise TypeError("targetNotificationLevel must be str")
                else:
                    raise TypeError("targetNotificationCount must be int")
            else:
                raise TypeError("targetNotificationTitle must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetNotificationTitle(self):
        return self._targetNotificationTitle

    @targetNotificationTitle.setter
    def targetNotificationTitle(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetNotificationTitle = value
                self.update_update_informations()
            else:
                raise TypeError("targetNotificationTitle must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetNotificationCount(self):
        return self._targetNotificationCount

    @targetNotificationCount.setter
    def targetNotificationCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetNotificationCount = value
                self.update_update_informations()
            else:
                raise TypeError("targetNotificationCount must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetNotificationLevel(self):
        return self._targetNotificationLevel

    @targetNotificationLevel.setter
    def targetNotificationLevel(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetNotificationLevel = value
                self.update_update_informations()
            else:
                raise TypeError("targetNotificationLevel must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetNotificationSender(self):
        return self._targetNotificationSender

    @targetNotificationSender.setter
    def targetNotificationSender(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetNotificationSender = value
                self.update_update_informations()
            else:
                raise TypeError("targetNotificationSender must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetNotificationTitle_conformity(self):
        """
            method used for check the targetNotificationTitle attribute conformity

                return:
                    bool
        """
        targetNotificationTitleIsConform = False

        if self.check_attribute_type_conformity(self.targetNotificationTitle, str):
            targetNotificationTitleIsConform = True

        return targetNotificationTitleIsConform

    def check_targetNotificationCount_conformity(self):
        """
            method used for check the targetNotificationCount attribute conformity

                return:
                    bool
        """
        targetNotificationCountIsConform = False

        if self.check_attribute_type_conformity(self.targetNotificationCount, int):
            targetNotificationCountIsConform = True

        return targetNotificationCountIsConform

    def check_targetNotificationLevel_conformity(self):
        """
            method used for check the targetNotificationLevel attribute conformity

                return:
                    bool
        """
        targetNotificationLevelIsConform = False

        if self.check_attribute_type_conformity(self.targetNotificationLevel, str):
            targetNotificationLevelIsConform = True

        return targetNotificationLevelIsConform

    def check_targetNotificationSender_conformity(self):
        """
            method used for check the targetNotificationSender attribute conformity

                return:
                    bool
        """
        targetNotificationSenderIsConform = False

        if self.check_attribute_type_conformity(self.targetNotificationSender, str):
            targetNotificationSenderIsConform = True

        return targetNotificationSenderIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetNotificationTitle_conformity()
                    and self.check_targetNotificationCount_conformity()
                    and self.check_targetNotificationLevel_conformity()
                    and self.check_targetNotificationSender_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: Notification):
        """
            method used for set target class and notification information from a Notification instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Notification):
                if self.set_target_from_notification(instance):
                    success = True

        return success

    def set_target_from_notification(self, targetNotification: Notification):
        """
            method used for set target class and notification information from a Notification instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetNotification, Notification):
                if targetNotification.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetNotification):
                        self.targetNotificationTitle = targetNotification.notificationTitle
                        self.targetNotificationCount = targetNotification.notificationCount
                        self.targetNotificationLevel = targetNotification.notificationLevel
                        self.targetNotificationSender = targetNotification.notificationSender
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetNotificationTitle":
                        self.targetNotificationTitle = updateData[key]
                        success = True

                    elif key == "targetNotificationCount":
                        self.targetNotificationCount = updateData[key]
                        success = True

                    elif key == "targetNotificationLevel":
                        self.targetNotificationLevel = updateData[key]
                        success = True

                    elif key == "targetNotificationSender":
                        self.targetNotificationSender = updateData[key]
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
                    'targetNotificationTitle': self.targetNotificationTitle,
                    'targetNotificationCount': self.targetNotificationCount,
                    'targetNotificationLevel': self.targetNotificationLevel,
                    'targetNotificationSender': self.targetNotificationSender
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
                    self.targetNotificationTitle = data['targetNotificationTitle']
                    self.targetNotificationCount = data['targetNotificationCount']
                    self.targetNotificationLevel = data['targetNotificationLevel']
                    self.targetNotificationSender = data['targetNotificationSender']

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
                targetNotificationTitle: {self.targetNotificationTitle}\n\
                targetNotificationCount: {self.targetNotificationCount}\n\
                targetNotificationLevel: {self.targetNotificationLevel}\n\
                targetNotificationSender: {self.targetNotificationSender}\n")
        else:
            return NOT_CONFORM_TEXT
