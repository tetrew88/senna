"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.networks.networkClient import *

"""basic values"""
BASIC_DESCRIPTION = "instance of network client event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all network client event of the core"

class NetworkClientEvent(ClassEvent):
    """
        class contained all basic information/functionality of all network client event of the core:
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

                targetNetworkClientName: str
                targetNetworkClientServerName: str
                targetNetworkClientIsConnected: bool
                targetNetworkClientIsRunning: bool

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
                    targetId: id of the target network client instance (int)
                    targetClassUuid: uuid of the target network client instance (str)
                    targetClassName: class name of the target network client instance (str)
                    targetClassId: class id of the target network client instance (int)
                    targetClassCode: class code of the target network client instance (int)

                target network client information:
                    targetNetworkClientName: networkClientName of the target network client (str)
                    targetNetworkClientServerName: networkClientServerName of the target network client (str)
                    targetNetworkClientIsConnected: networkClientIsConnected of the target network client (bool)
                    targetNetworkClientIsRunning: networkClientIsRunning of the target network client (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NetworkClientEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NetworkClientEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NetworkClientEvent)

                check methods:
                    check_targetNetworkClientName_conformity: method used for check the conformity of the targetNetworkClientName attribute (return: bool)
                    check_targetNetworkClientServerName_conformity: method used for check the conformity of the targetNetworkClientServerName attribute (return: bool)
                    check_targetNetworkClientIsConnected_conformity: method used for check the conformity of the targetNetworkClientIsConnected attribute (return: bool)
                    check_targetNetworkClientIsRunning_conformity: method used for check the conformity of the targetNetworkClientIsRunning attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and network client information from a NetworkClient instance, refuse other instance (return: bool)
                    set_target_from_networkClient: method used for set target class and network client information from a NetworkClient instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetNetworkClientName: str = "", targetNetworkClientServerName: str = "", targetNetworkClientIsConnected: bool = False, targetNetworkClientIsRunning: bool = False, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "networkClientEvent", event: str = "network client event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "NetworkClientEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NetworkClientEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetNetworkClientName, str):
                if self.check_attribute_type_conformity(targetNetworkClientServerName, str):
                    if self.check_attribute_type_conformity(targetNetworkClientIsConnected, bool):
                        if self.check_attribute_type_conformity(targetNetworkClientIsRunning, bool):
                            self._targetNetworkClientName = targetNetworkClientName
                            self._targetNetworkClientServerName = targetNetworkClientServerName
                            self._targetNetworkClientIsConnected = targetNetworkClientIsConnected
                            self._targetNetworkClientIsRunning = targetNetworkClientIsRunning
                        else:
                            raise TypeError("targetNetworkClientIsRunning must be bool")
                    else:
                        raise TypeError("targetNetworkClientIsConnected must be bool")
                else:
                    raise TypeError("targetNetworkClientServerName must be str")
            else:
                raise TypeError("targetNetworkClientName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetNetworkClientName(self):
        return self._targetNetworkClientName

    @targetNetworkClientName.setter
    def targetNetworkClientName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetNetworkClientName = value
                self.update_update_informations()
            else:
                raise TypeError("targetNetworkClientName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetNetworkClientServerName(self):
        return self._targetNetworkClientServerName

    @targetNetworkClientServerName.setter
    def targetNetworkClientServerName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetNetworkClientServerName = value
                self.update_update_informations()
            else:
                raise TypeError("targetNetworkClientServerName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetNetworkClientIsConnected(self):
        return self._targetNetworkClientIsConnected

    @targetNetworkClientIsConnected.setter
    def targetNetworkClientIsConnected(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetNetworkClientIsConnected = value
                self.update_update_informations()
            else:
                raise TypeError("targetNetworkClientIsConnected must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetNetworkClientIsRunning(self):
        return self._targetNetworkClientIsRunning

    @targetNetworkClientIsRunning.setter
    def targetNetworkClientIsRunning(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetNetworkClientIsRunning = value
                self.update_update_informations()
            else:
                raise TypeError("targetNetworkClientIsRunning must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetNetworkClientName_conformity(self):
        """
            method used for check the targetNetworkClientName attribute conformity

                return:
                    bool
        """
        targetNetworkClientNameIsConform = False

        if self.check_attribute_type_conformity(self.targetNetworkClientName, str):
            targetNetworkClientNameIsConform = True

        return targetNetworkClientNameIsConform

    def check_targetNetworkClientServerName_conformity(self):
        """
            method used for check the targetNetworkClientServerName attribute conformity

                return:
                    bool
        """
        targetNetworkClientServerNameIsConform = False

        if self.check_attribute_type_conformity(self.targetNetworkClientServerName, str):
            targetNetworkClientServerNameIsConform = True

        return targetNetworkClientServerNameIsConform

    def check_targetNetworkClientIsConnected_conformity(self):
        """
            method used for check the targetNetworkClientIsConnected attribute conformity

                return:
                    bool
        """
        targetNetworkClientIsConnectedIsConform = False

        if self.check_attribute_type_conformity(self.targetNetworkClientIsConnected, bool):
            targetNetworkClientIsConnectedIsConform = True

        return targetNetworkClientIsConnectedIsConform

    def check_targetNetworkClientIsRunning_conformity(self):
        """
            method used for check the targetNetworkClientIsRunning attribute conformity

                return:
                    bool
        """
        targetNetworkClientIsRunningIsConform = False

        if self.check_attribute_type_conformity(self.targetNetworkClientIsRunning, bool):
            targetNetworkClientIsRunningIsConform = True

        return targetNetworkClientIsRunningIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetNetworkClientName_conformity()
                    and self.check_targetNetworkClientServerName_conformity()
                    and self.check_targetNetworkClientIsConnected_conformity()
                    and self.check_targetNetworkClientIsRunning_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: NetworkClient):
        """
            method used for set target class and network client information from a NetworkClient instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, NetworkClient):
                if self.set_target_from_networkClient(instance):
                    success = True

        return success

    def set_target_from_networkClient(self, targetNetworkClient: NetworkClient):
        """
            method used for set target class and network client information from a NetworkClient instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetNetworkClient, NetworkClient):
                if targetNetworkClient.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetNetworkClient):
                        self.targetNetworkClientName = targetNetworkClient.networkClientName
                        self.targetNetworkClientServerName = targetNetworkClient.networkClientServerName
                        self.targetNetworkClientIsConnected = targetNetworkClient.networkClientIsConnected
                        self.targetNetworkClientIsRunning = targetNetworkClient.networkClientIsRunning
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetNetworkClientName":
                        self.targetNetworkClientName = updateData[key]
                        success = True

                    elif key == "targetNetworkClientServerName":
                        self.targetNetworkClientServerName = updateData[key]
                        success = True

                    elif key == "targetNetworkClientIsConnected":
                        self.targetNetworkClientIsConnected = updateData[key]
                        success = True

                    elif key == "targetNetworkClientIsRunning":
                        self.targetNetworkClientIsRunning = updateData[key]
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
                    'targetNetworkClientName': self.targetNetworkClientName,
                    'targetNetworkClientServerName': self.targetNetworkClientServerName,
                    'targetNetworkClientIsConnected': self.targetNetworkClientIsConnected,
                    'targetNetworkClientIsRunning': self.targetNetworkClientIsRunning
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
                    self.targetNetworkClientName = data['targetNetworkClientName']
                    self.targetNetworkClientServerName = data['targetNetworkClientServerName']
                    self.targetNetworkClientIsConnected = data['targetNetworkClientIsConnected']
                    self.targetNetworkClientIsRunning = data['targetNetworkClientIsRunning']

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
                targetNetworkClientName: {self.targetNetworkClientName}\n\
                targetNetworkClientServerName: {self.targetNetworkClientServerName}\n\
                targetNetworkClientIsConnected: {self.targetNetworkClientIsConnected}\n\
                targetNetworkClientIsRunning: {self.targetNetworkClientIsRunning}\n")
        else:
            return NOT_CONFORM_TEXT
