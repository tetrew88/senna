"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of class comparison event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a class comparison event"

class ClassComparisonEvent(ClassEvent):
    """
        class contained all basic information/functionality of a class comparison event:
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

                comparedId: int
                comparedClassUuid: str
                comparedClassName: str
                comparedClassId: int
                comparedClassCode: int
                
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
                    targetId: id of the primary target element compared (int)
                    targetClassUuid: uuid of the primary target element compared (str)
                    targetClassName: name of the primary target class compared (str)
                    targetClassId: id of the primary target class compared (int)
                    targetClassCode: code of the primary target class compared (int)

                compared information:
                    comparedId: id of the second element compared (int)
                    comparedClassUuid: uuid of the second element compared (str)
                    comparedClassName: name of the second class compared (str)
                    comparedClassId: id of the second class compared (int)
                    comparedClassCode: code of the second class compared (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ClassComparisonEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ClassComparisonEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ClassComparisonEvent)

                check methods:
                    check_comparedId_conformity: method used for check the conformity of the comparedId attribute (return: bool)
                    check_comparedClassUuid_conformity: method used for check the conformity of the comparedClassUuid attribute (return: bool)
                    check_comparedClassName_conformity: method used for check the conformity of the comparedClassName attribute (return: bool)
                    check_comparedClassId_conformity: method used for check the conformity of the comparedClassId attribute (return: bool)
                    check_comparedClassCode_conformity: method used for check the conformity of the comparedClassCode attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_compared_from_instance: method used for set compared information from a MainClass instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "classComparisonEvent", event: str = "class comparison event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ClassComparisonEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ClassComparisonEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(comparedId, int):
                if self.check_attribute_type_conformity(comparedClassUuid, str):
                    if self.check_attribute_type_conformity(comparedClassName, str):
                        if self.check_attribute_type_conformity(comparedClassId, int):
                            if self.check_attribute_type_conformity(comparedClassCode, int):
                                self._comparedId = comparedId
                                self._comparedClassUuid = comparedClassUuid
                                self._comparedClassName = comparedClassName
                                self._comparedClassId = comparedClassId
                                self._comparedClassCode = comparedClassCode
                            else:
                                raise TypeError("comparedClassCode must be int")
                        else:
                            raise TypeError("comparedClassId must be int")
                    else:
                        raise TypeError("comparedClassName must be str")
                else:
                    raise TypeError("comparedClassUuid must be str")
            else:
                raise TypeError("comparedId must be int")

        except Exception as error:
            raise error


    ###Properties###
    @property
    def comparedId(self):
        return self._comparedId

    @comparedId.setter
    def comparedId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._comparedId = value
                self.update_update_informations()
            else:
                raise TypeError("comparedId must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def comparedClassUuid(self):
        return self._comparedClassUuid

    @comparedClassUuid.setter
    def comparedClassUuid(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._comparedClassUuid = value
                self.update_update_informations()
            else:
                raise TypeError("comparedClassUuid must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def comparedClassName(self):
        return self._comparedClassName

    @comparedClassName.setter
    def comparedClassName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._comparedClassName = value
                self.update_update_informations()
            else:
                raise TypeError("comparedClassName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def comparedClassId(self):
        return self._comparedClassId

    @comparedClassId.setter
    def comparedClassId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._comparedClassId = value
                self.update_update_informations()
            else:
                raise TypeError("comparedClassId must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def comparedClassCode(self):
        return self._comparedClassCode

    @comparedClassCode.setter
    def comparedClassCode(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._comparedClassCode = value
                self.update_update_informations()
            else:
                raise TypeError("comparedClassCode must be int")
        else:
            raise PermissionError("readOnly class")


    ###methods###
    """check methods"""
    def check_comparedId_conformity(self):
        """
            method used for check the comparedId attribute conformity

                return:
                    bool
        """
        comparedIdIsConform = False

        if self.check_attribute_type_conformity(self.comparedId, int):
            comparedIdIsConform = True

        return comparedIdIsConform

    def check_comparedClassUuid_conformity(self):
        """
            method used for check the comparedClassUuid attribute conformity

                return:
                    bool
        """
        comparedClassUuidIsConform = False

        if self.check_attribute_type_conformity(self.comparedClassUuid, str):
            comparedClassUuidIsConform = True

        return comparedClassUuidIsConform

    def check_comparedClassName_conformity(self):
        """
            method used for check the comparedClassName attribute conformity

                return:
                    bool
        """
        comparedClassNameIsConform = False

        if self.check_attribute_type_conformity(self.comparedClassName, str):
            comparedClassNameIsConform = True

        return comparedClassNameIsConform

    def check_comparedClassId_conformity(self):
        """
            method used for check the comparedClassId attribute conformity

                return:
                    bool
        """
        comparedClassIdIsConform = False

        if self.check_attribute_type_conformity(self.comparedClassId, int):
            comparedClassIdIsConform = True

        return comparedClassIdIsConform

    def check_comparedClassCode_conformity(self):
        """
            method used for check the comparedClassCode attribute conformity

                return:
                    bool
        """
        comparedClassCodeIsConform = False

        if self.check_attribute_type_conformity(self.comparedClassCode, int):
            comparedClassCodeIsConform = True

        return comparedClassCodeIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_comparedId_conformity() and self.check_comparedClassUuid_conformity()
                    and self.check_comparedClassName_conformity() and self.check_comparedClassId_conformity()
                    and self.check_comparedClassCode_conformity()):
                attributesAreConform = True

        return attributesAreConform


    """set methods"""
    def set_compared_from_instance(self, instance: MainClass):
        """
            method used for set compared information from a MainClass instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, MainClass):
                if instance.check_conformity():
                    self.comparedId = instance.id
                    self.comparedClassUuid = instance.uuid
                    self.comparedClassName = instance.className
                    self.comparedClassId = instance.classId
                    self.comparedClassCode = instance.classCode
                    success = True

        return success


    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "comparedId":
                        self.comparedId = updateData[key]
                        success = True

                    elif key == "comparedClassUuid":
                        self.comparedClassUuid = updateData[key]
                        success = True

                    elif key == "comparedClassName":
                        self.comparedClassName = updateData[key]
                        success = True

                    elif key == "comparedClassId":
                        self.comparedClassId = updateData[key]
                        success = True

                    elif key == "comparedClassCode":
                        self.comparedClassCode = updateData[key]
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
                    'comparedId': self.comparedId,
                    'comparedClassUuid': self.comparedClassUuid,
                    'comparedClassName': self.comparedClassName,
                    'comparedClassId': self.comparedClassId,
                    'comparedClassCode': self.comparedClassCode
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
                    self.comparedId = data['comparedId']
                    self.comparedClassUuid = data['comparedClassUuid']
                    self.comparedClassName = data['comparedClassName']
                    self.comparedClassId = data['comparedClassId']
                    self.comparedClassCode = data['comparedClassCode']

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
                comparedId: {self.comparedId}\n\
                comparedClassUuid: {self.comparedClassUuid}\n\
                comparedClassName: {self.comparedClassName}\n\
                comparedClassId: {self.comparedClassId}\n\
                comparedClassCode: {self.comparedClassCode}\n")
        else:
            return NOT_CONFORM_TEXT
