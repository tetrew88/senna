"""extra import"""

"""core imports"""
from classes.events.errors.classErrors.classAttributeNotConform import *
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceError import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device attribute not conform error"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a home automation device attribute not conform error"

class HomeAutomationDeviceAttributeNotConform(ClassAttributeNotConform, HomeAutomationDeviceError):
    """
        class contained all basic information/functionality of a home automation device attribute not conform error:
            heritage:
                MainClass
                Exception
                Event
                Error
                ClassEvent
                ClassError
                ClassAttributeNotConform
                HomeAutomationDeviceEvent
                HomeAutomationDeviceError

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

                attributeName: str
                expectedType: str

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
                    targetId: id of the target home automation device whose attribute is not conform (int)
                    targetClassUuid: uuid of the home automation device whose attribute is not conform (str)
                    targetClassName: class name of the home automation device whose attribute is not conform (str)
                    targetClassId: class id of the home automation device whose attribute is not conform (int)
                    targetClassCode: class code of the home automation device whose attribute is not conform (int)

                target home automation device information:
                    targetHomeAutomationDeviceName: name of the target device, chosen by the user (str)
                    targetHomeAutomationDeviceRole: what the target device does in the domicile, example: lighting (str)
                    targetHomeAutomationDeviceDomicileId: identifier of the domicile of the target device (str)
                    targetHomeAutomationDevicePlaceId: identifier of the place of the target device, a room or an exterior (str)
                    targetHomeAutomationDeviceProtocolName: protocol of the target device, its address is never in an event (str)
                    targetHomeAutomationDeviceEngineName: program which controls the target device (str)
                    targetHomeAutomationDeviceIsReachable: allow to know if the target device answers (bool)

                attribute conformity information:
                    attributeName: name of the non-conform attribute (str)
                    expectedType: expected type name of the non-conform attribute (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceAttributeNotConform)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceAttributeNotConform)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceAttributeNotConform)

                check methods:
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, attributeName: str = "", expectedType: str = "", targetHomeAutomationDeviceName: str = "", targetHomeAutomationDeviceRole: str = "", targetHomeAutomationDeviceDomicileId: str = "", targetHomeAutomationDevicePlaceId: str = "", targetHomeAutomationDeviceProtocolName: str = "", targetHomeAutomationDeviceEngineName: str = "", targetHomeAutomationDeviceIsReachable: bool = False, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "homeAutomationDeviceError", event: str = "home automation device attribute not conform", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = CODE_NOT_CONFORM, eventLevel: int = LEVEL_MEDIUM, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceAttributeNotConform", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceAttributeNotConform", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ClassAttributeNotConform.__init__(self,
                                              attributeName=attributeName,
                                              expectedType=expectedType,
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

    ###methods###
    """check methods"""
    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassAttributeNotConform.check_attributes_conformity(self):
            if (self.check_targetHomeAutomationDeviceName_conformity()
                    and self.check_targetHomeAutomationDeviceRole_conformity()
                    and self.check_targetHomeAutomationDeviceDomicileId_conformity()
                    and self.check_targetHomeAutomationDevicePlaceId_conformity()
                    and self.check_targetHomeAutomationDeviceProtocolName_conformity()
                    and self.check_targetHomeAutomationDeviceEngineName_conformity()
                    and self.check_targetHomeAutomationDeviceIsReachable_conformity()):
                attributesAreConform = True

        return attributesAreConform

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
                if ClassAttributeNotConform.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = ClassAttributeNotConform.to_dict(self, excludeChecksum)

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

                    if ClassAttributeNotConform.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{ClassAttributeNotConform.__str__(self)}\
                targetHomeAutomationDeviceName: {self.targetHomeAutomationDeviceName}\n\
                targetHomeAutomationDeviceRole: {self.targetHomeAutomationDeviceRole}\n\
                targetHomeAutomationDeviceDomicileId: {self.targetHomeAutomationDeviceDomicileId}\n\
                targetHomeAutomationDevicePlaceId: {self.targetHomeAutomationDevicePlaceId}\n\
                targetHomeAutomationDeviceProtocolName: {self.targetHomeAutomationDeviceProtocolName}\n\
                targetHomeAutomationDeviceEngineName: {self.targetHomeAutomationDeviceEngineName}\n\
                targetHomeAutomationDeviceIsReachable: {self.targetHomeAutomationDeviceIsReachable}\n")
        else:
            return NOT_CONFORM_TEXT
