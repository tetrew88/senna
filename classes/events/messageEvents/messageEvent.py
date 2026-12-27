"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.messages.message import *

"""basic values"""
BASIC_DESCRIPTION = "instance of message event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all message event of the core"

class MessageEvent(ClassEvent):
    """
        class contained all basic information/functionality of all message event of the core:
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

                targetMessageSender: str
                targetMessageRecipient: str
                targetMessageSubject: str
                targetMessageContentName: str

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
                    eventCode: code of the event, see the error code values of globalValues.py (int (0: no code))
                    eventLevel: level of the event (int (0: default, 1: low, 2: medium, 3: high))
                    processed: allow to know if the event was processed, see treat and untreat (bool)

                target information:
                    targetId: id of the target message instance (int)
                    targetClassUuid: uuid of the target message instance (str)
                    targetClassName: class name of the target message instance (str)
                    targetClassId: class id of the target message instance (int)
                    targetClassCode: class code of the target message instance (int)

                target message information:
                    targetMessageSender: messageSender of the target message (str)
                    targetMessageRecipient: messageRecipient of the target message (str)
                    targetMessageSubject: messageSubject of the target message (str)
                    targetMessageContentName: messageContentName of the target message (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MessageEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MessageEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MessageEvent)

                check methods:
                    check_targetMessageSender_conformity: method used for check the conformity of the targetMessageSender attribute (return: bool)
                    check_targetMessageRecipient_conformity: method used for check the conformity of the targetMessageRecipient attribute (return: bool)
                    check_targetMessageSubject_conformity: method used for check the conformity of the targetMessageSubject attribute (return: bool)
                    check_targetMessageContentName_conformity: method used for check the conformity of the targetMessageContentName attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and message information from a Message instance, refuse other instance (return: bool)
                    set_target_from_message: method used for set target class and message information from a Message instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetMessageSender: str = "", targetMessageRecipient: str = "", targetMessageSubject: str = "", targetMessageContentName: str = "", targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "messageEvent", event: str = "message event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "MessageEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MessageEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetMessageSender, str):
                if self.check_attribute_type_conformity(targetMessageRecipient, str):
                    if self.check_attribute_type_conformity(targetMessageSubject, str):
                        if self.check_attribute_type_conformity(targetMessageContentName, str):
                            self._targetMessageSender = targetMessageSender
                            self._targetMessageRecipient = targetMessageRecipient
                            self._targetMessageSubject = targetMessageSubject
                            self._targetMessageContentName = targetMessageContentName
                        else:
                            raise TypeError("targetMessageContentName must be str")
                    else:
                        raise TypeError("targetMessageSubject must be str")
                else:
                    raise TypeError("targetMessageRecipient must be str")
            else:
                raise TypeError("targetMessageSender must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetMessageSender(self):
        return self._targetMessageSender

    @targetMessageSender.setter
    def targetMessageSender(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetMessageSender = value
                self.update_update_informations()
            else:
                raise TypeError("targetMessageSender must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetMessageRecipient(self):
        return self._targetMessageRecipient

    @targetMessageRecipient.setter
    def targetMessageRecipient(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetMessageRecipient = value
                self.update_update_informations()
            else:
                raise TypeError("targetMessageRecipient must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetMessageSubject(self):
        return self._targetMessageSubject

    @targetMessageSubject.setter
    def targetMessageSubject(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetMessageSubject = value
                self.update_update_informations()
            else:
                raise TypeError("targetMessageSubject must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetMessageContentName(self):
        return self._targetMessageContentName

    @targetMessageContentName.setter
    def targetMessageContentName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetMessageContentName = value
                self.update_update_informations()
            else:
                raise TypeError("targetMessageContentName must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetMessageSender_conformity(self):
        """
            method used for check the targetMessageSender attribute conformity

                return:
                    bool
        """
        targetMessageSenderIsConform = False

        if self.check_attribute_type_conformity(self.targetMessageSender, str):
            targetMessageSenderIsConform = True

        return targetMessageSenderIsConform

    def check_targetMessageRecipient_conformity(self):
        """
            method used for check the targetMessageRecipient attribute conformity

                return:
                    bool
        """
        targetMessageRecipientIsConform = False

        if self.check_attribute_type_conformity(self.targetMessageRecipient, str):
            targetMessageRecipientIsConform = True

        return targetMessageRecipientIsConform

    def check_targetMessageSubject_conformity(self):
        """
            method used for check the targetMessageSubject attribute conformity

                return:
                    bool
        """
        targetMessageSubjectIsConform = False

        if self.check_attribute_type_conformity(self.targetMessageSubject, str):
            targetMessageSubjectIsConform = True

        return targetMessageSubjectIsConform

    def check_targetMessageContentName_conformity(self):
        """
            method used for check the targetMessageContentName attribute conformity

                return:
                    bool
        """
        targetMessageContentNameIsConform = False

        if self.check_attribute_type_conformity(self.targetMessageContentName, str):
            targetMessageContentNameIsConform = True

        return targetMessageContentNameIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetMessageSender_conformity()
                    and self.check_targetMessageRecipient_conformity()
                    and self.check_targetMessageSubject_conformity()
                    and self.check_targetMessageContentName_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: Message):
        """
            method used for set target class and message information from a Message instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, Message):
                if self.set_target_from_message(instance):
                    success = True

        return success

    def set_target_from_message(self, targetMessage: Message):
        """
            method used for set target class and message information from a Message instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetMessage, Message):
                if targetMessage.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetMessage):
                        self.targetMessageSender = targetMessage.messageSender
                        self.targetMessageRecipient = targetMessage.messageRecipient
                        self.targetMessageSubject = targetMessage.messageSubject
                        self.targetMessageContentName = targetMessage.messageContentName
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetMessageSender":
                        self.targetMessageSender = updateData[key]
                        success = True

                    elif key == "targetMessageRecipient":
                        self.targetMessageRecipient = updateData[key]
                        success = True

                    elif key == "targetMessageSubject":
                        self.targetMessageSubject = updateData[key]
                        success = True

                    elif key == "targetMessageContentName":
                        self.targetMessageContentName = updateData[key]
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
                    'targetMessageSender': self.targetMessageSender,
                    'targetMessageRecipient': self.targetMessageRecipient,
                    'targetMessageSubject': self.targetMessageSubject,
                    'targetMessageContentName': self.targetMessageContentName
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
                    self.targetMessageSender = data['targetMessageSender']
                    self.targetMessageRecipient = data['targetMessageRecipient']
                    self.targetMessageSubject = data['targetMessageSubject']
                    self.targetMessageContentName = data['targetMessageContentName']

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
                targetMessageSender: {self.targetMessageSender}\n\
                targetMessageRecipient: {self.targetMessageRecipient}\n\
                targetMessageSubject: {self.targetMessageSubject}\n\
                targetMessageContentName: {self.targetMessageContentName}\n")
        else:
            return NOT_CONFORM_TEXT
