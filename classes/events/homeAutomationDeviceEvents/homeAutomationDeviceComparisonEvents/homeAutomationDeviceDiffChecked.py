"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceComparisonEvents.homeAutomationDeviceComparisonEvent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device diff checked event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a home automation device diff checked event"

BASIC_DIFFERENCES = {}#!dict!
BASIC_HIDDEN_VALUE = "hidden"

class HomeAutomationDeviceDiffChecked(HomeAutomationDeviceComparisonEvent):
    """
        class contained all basic information/functionality of a home automation device diff checked event:
            heritage:
                MainClass
                Exception
                Event
                ClassEvent
                ClassComparisonEvent
                HomeAutomationDeviceEvent
                HomeAutomationDeviceComparisonEvent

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

                comparedId: int
                comparedClassUuid: str
                comparedClassName: str
                comparedClassId: int
                comparedClassCode: int

                differences: dict
                isEqual: bool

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
                    targetId: id of the primary target home automation device compared (int)
                    targetClassUuid: uuid of the primary target home automation device compared (str)
                    targetClassName: class name of the primary target home automation device compared (str)
                    targetClassId: class id of the primary target home automation device compared (int)
                    targetClassCode: class code of the primary target home automation device compared (int)

                target home automation device information:
                    targetHomeAutomationDeviceName: name of the target device, chosen by the user (str)
                    targetHomeAutomationDeviceRole: what the target device does in the domicile, example: lighting (str)
                    targetHomeAutomationDeviceDomicileId: identifier of the domicile of the target device (str)
                    targetHomeAutomationDevicePlaceId: identifier of the place of the target device, a room or an exterior (str)
                    targetHomeAutomationDeviceProtocolName: protocol of the target device, its address is never in an event (str)
                    targetHomeAutomationDeviceEngineName: program which controls the target device (str)
                    targetHomeAutomationDeviceIsReachable: allow to know if the target device answers (bool)

                compared information:
                    comparedId: id of the second home automation device compared (int)
                    comparedClassUuid: uuid of the second home automation device compared (str)
                    comparedClassName: class name of the second home automation device compared (str)
                    comparedClassId: class id of the second home automation device compared (int)
                    comparedClassCode: class code of the second home automation device compared (int)

                diff information:
                    differences: dictionary of detected differences between both instances (dict)
                    isEqual: allow to know if both instances were equal (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceDiffChecked)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceDiffChecked)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceDiffChecked)

                check methods:
                    check_differences_conformity: method used for check the conformity of the differences attribute (return: bool)
                    check_isEqual_conformity: method used for check the conformity of the isEqual attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                compare methods:
                    compare_instances: method used for compare two HomeAutomationDevice instances and populate diff data, the addresses and the secret values are hidden (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, differences: dict = None, isEqual: bool = True, comparedId: int = 0, comparedClassUuid: str = "", comparedClassName: str = "", comparedClassId: int = 0, comparedClassCode: int = 0, targetHomeAutomationDeviceName: str = "", targetHomeAutomationDeviceRole: str = "", targetHomeAutomationDeviceDomicileId: str = "", targetHomeAutomationDevicePlaceId: str = "", targetHomeAutomationDeviceProtocolName: str = "", targetHomeAutomationDeviceEngineName: str = "", targetHomeAutomationDeviceIsReachable: bool = False, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "homeAutomationDeviceComparisonEvent", event: str = "home automation device diff checked", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceDiffChecked", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceDiffChecked", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            HomeAutomationDeviceComparisonEvent.__init__(self,
                                                         comparedId=comparedId,
                                                         comparedClassUuid=comparedClassUuid,
                                                         comparedClassName=comparedClassName,
                                                         comparedClassId=comparedClassId,
                                                         comparedClassCode=comparedClassCode,
                                                         targetHomeAutomationDeviceName=targetHomeAutomationDeviceName,
                                                         targetHomeAutomationDeviceRole=targetHomeAutomationDeviceRole,
                                                         targetHomeAutomationDeviceDomicileId=targetHomeAutomationDeviceDomicileId,
                                                         targetHomeAutomationDevicePlaceId=targetHomeAutomationDevicePlaceId,
                                                         targetHomeAutomationDeviceProtocolName=targetHomeAutomationDeviceProtocolName,
                                                         targetHomeAutomationDeviceEngineName=targetHomeAutomationDeviceEngineName,
                                                         targetHomeAutomationDeviceIsReachable=targetHomeAutomationDeviceIsReachable,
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

            if differences is None or self.check_attribute_type_conformity(differences, dict):
                if self.check_attribute_type_conformity(isEqual, bool):
                    if differences is None:
                        self._differences = copy.deepcopy(BASIC_DIFFERENCES)
                    else:
                        self._differences = copy.deepcopy(BASIC_DIFFERENCES | differences)

                    self._isEqual = isEqual
                else:
                    raise TypeError("isEqual must be bool")
            else:
                raise TypeError("differences must be dict")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def differences(self):
        if self.readOnly:
            return copy.deepcopy(self._differences)

        return self._differences

    @differences.setter
    def differences(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, dict):
                self._differences = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("differences must be dict")
        else:
            raise PermissionError("readOnly class")

    @property
    def isEqual(self):
        return self._isEqual

    @isEqual.setter
    def isEqual(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._isEqual = value
                self.update_update_informations()
            else:
                raise TypeError("isEqual must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_differences_conformity(self):
        """
            method used for check the differences attribute conformity

                return:
                    bool
        """
        differencesIsConform = False

        if self.check_attribute_type_conformity(self.differences, dict):
            differencesIsConform = True

        return differencesIsConform

    def check_isEqual_conformity(self):
        """
            method used for check the isEqual attribute conformity

                return:
                    bool
        """
        isEqualIsConform = False

        if self.check_attribute_type_conformity(self.isEqual, bool):
            isEqualIsConform = True

        return isEqualIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if HomeAutomationDeviceComparisonEvent.check_attributes_conformity(self):
            if self.check_differences_conformity() and self.check_isEqual_conformity():
                attributesAreConform = True

        return attributesAreConform

    """compare methods"""
    def compare_instances(self, primaryInstance: HomeAutomationDevice, comparedInstance: HomeAutomationDevice):
        """
            method used for compare two HomeAutomationDevice instances and populate diff data, the addresses and the secret values are hidden

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(primaryInstance, HomeAutomationDevice) and isinstance(comparedInstance, HomeAutomationDevice):
                if primaryInstance.check_conformity() and comparedInstance.check_conformity():
                    if self.set_target_from_instance(primaryInstance) and self.set_compared_from_instance(comparedInstance):
                        differences = primaryInstance.diff(comparedInstance)

                        for name in primaryInstance.get_hidden_attributes_names():
                            if name in differences.keys():
                                differences[name] = {"old": BASIC_HIDDEN_VALUE, "new": BASIC_HIDDEN_VALUE}

                        # only the contents of the values, a secret content is hidden
                        if "homeAutomationDeviceValues" in differences.keys():
                            differences["homeAutomationDeviceValues"] = {"old": primaryInstance.get_values_contents(), "new": comparedInstance.get_values_contents()}

                        self.differences = differences
                        self.isEqual = (primaryInstance == comparedInstance)
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "differences":
                        self.differences = updateData[key]
                        success = True

                    elif key == "isEqual":
                        self.isEqual = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if HomeAutomationDeviceComparisonEvent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = HomeAutomationDeviceComparisonEvent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'differences': self.differences,
                    'isEqual': self.isEqual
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
                    self.differences = data['differences']
                    self.isEqual = data['isEqual']

                    if HomeAutomationDeviceComparisonEvent.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{HomeAutomationDeviceComparisonEvent.__str__(self)}\
                differences: {self.differences}\n\
                isEqual: {self.isEqual}\n")
        else:
            return NOT_CONFORM_TEXT
