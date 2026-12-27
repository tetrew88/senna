"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.events.classEvents.classEvent import *
from classes.networks.networkServer import *

"""basic values"""
BASIC_DESCRIPTION = "instance of network server event"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all network server event of the core"

class NetworkServerEvent(ClassEvent):
    """
        class contained all basic information/functionality of all network server event of the core:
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

                targetNetworkServerName: str
                targetNetworkServerPort: int
                targetNetworkServerClientsCount: int
                targetNetworkServerIsRunning: bool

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
                    targetId: id of the target network server instance (int)
                    targetClassUuid: uuid of the target network server instance (str)
                    targetClassName: class name of the target network server instance (str)
                    targetClassId: class id of the target network server instance (int)
                    targetClassCode: class code of the target network server instance (int)

                target network server information:
                    targetNetworkServerName: networkServerName of the target network server (str)
                    targetNetworkServerPort: networkServerPort of the target network server (int)
                    targetNetworkServerClientsCount: networkServerClientsCount of the target network server (int)
                    targetNetworkServerIsRunning: networkServerIsRunning of the target network server (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NetworkServerEvent)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NetworkServerEvent)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NetworkServerEvent)

                check methods:
                    check_targetNetworkServerName_conformity: method used for check the conformity of the targetNetworkServerName attribute (return: bool)
                    check_targetNetworkServerPort_conformity: method used for check the conformity of the targetNetworkServerPort attribute (return: bool)
                    check_targetNetworkServerClientsCount_conformity: method used for check the conformity of the targetNetworkServerClientsCount attribute (return: bool)
                    check_targetNetworkServerIsRunning_conformity: method used for check the conformity of the targetNetworkServerIsRunning attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_target_from_instance: method used for set target class and network server information from a NetworkServer instance, refuse other instance (return: bool)
                    set_target_from_networkServer: method used for set target class and network server information from a NetworkServer instance (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, targetNetworkServerName: str = "", targetNetworkServerPort: int = 0, targetNetworkServerClientsCount: int = 0, targetNetworkServerIsRunning: bool = False, targetId: int = 0, targetClassUuid: str = "", targetClassName: str = "", targetClassId: int = 0, targetClassCode: int = 0, eventId: int = 0, eventType: str = "networkServerEvent", event: str = "network server event", subEvent: str = "", eventDatetime: datetime = None, eventCode: int = 0, eventLevel: int = 0, processed: bool = False, id: int = 0, readOnly: bool = True, classType: str = "NetworkServerEvent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NetworkServerEvent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(targetNetworkServerName, str):
                if self.check_attribute_type_conformity(targetNetworkServerPort, int):
                    if self.check_attribute_type_conformity(targetNetworkServerClientsCount, int):
                        if self.check_attribute_type_conformity(targetNetworkServerIsRunning, bool):
                            self._targetNetworkServerName = targetNetworkServerName
                            self._targetNetworkServerPort = targetNetworkServerPort
                            self._targetNetworkServerClientsCount = targetNetworkServerClientsCount
                            self._targetNetworkServerIsRunning = targetNetworkServerIsRunning
                        else:
                            raise TypeError("targetNetworkServerIsRunning must be bool")
                    else:
                        raise TypeError("targetNetworkServerClientsCount must be int")
                else:
                    raise TypeError("targetNetworkServerPort must be int")
            else:
                raise TypeError("targetNetworkServerName must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def targetNetworkServerName(self):
        return self._targetNetworkServerName

    @targetNetworkServerName.setter
    def targetNetworkServerName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._targetNetworkServerName = value
                self.update_update_informations()
            else:
                raise TypeError("targetNetworkServerName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetNetworkServerPort(self):
        return self._targetNetworkServerPort

    @targetNetworkServerPort.setter
    def targetNetworkServerPort(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetNetworkServerPort = value
                self.update_update_informations()
            else:
                raise TypeError("targetNetworkServerPort must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetNetworkServerClientsCount(self):
        return self._targetNetworkServerClientsCount

    @targetNetworkServerClientsCount.setter
    def targetNetworkServerClientsCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._targetNetworkServerClientsCount = value
                self.update_update_informations()
            else:
                raise TypeError("targetNetworkServerClientsCount must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def targetNetworkServerIsRunning(self):
        return self._targetNetworkServerIsRunning

    @targetNetworkServerIsRunning.setter
    def targetNetworkServerIsRunning(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._targetNetworkServerIsRunning = value
                self.update_update_informations()
            else:
                raise TypeError("targetNetworkServerIsRunning must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_targetNetworkServerName_conformity(self):
        """
            method used for check the targetNetworkServerName attribute conformity

                return:
                    bool
        """
        targetNetworkServerNameIsConform = False

        if self.check_attribute_type_conformity(self.targetNetworkServerName, str):
            targetNetworkServerNameIsConform = True

        return targetNetworkServerNameIsConform

    def check_targetNetworkServerPort_conformity(self):
        """
            method used for check the targetNetworkServerPort attribute conformity

                return:
                    bool
        """
        targetNetworkServerPortIsConform = False

        if self.check_attribute_type_conformity(self.targetNetworkServerPort, int):
            targetNetworkServerPortIsConform = True

        return targetNetworkServerPortIsConform

    def check_targetNetworkServerClientsCount_conformity(self):
        """
            method used for check the targetNetworkServerClientsCount attribute conformity

                return:
                    bool
        """
        targetNetworkServerClientsCountIsConform = False

        if self.check_attribute_type_conformity(self.targetNetworkServerClientsCount, int):
            targetNetworkServerClientsCountIsConform = True

        return targetNetworkServerClientsCountIsConform

    def check_targetNetworkServerIsRunning_conformity(self):
        """
            method used for check the targetNetworkServerIsRunning attribute conformity

                return:
                    bool
        """
        targetNetworkServerIsRunningIsConform = False

        if self.check_attribute_type_conformity(self.targetNetworkServerIsRunning, bool):
            targetNetworkServerIsRunningIsConform = True

        return targetNetworkServerIsRunningIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if ClassEvent.check_attributes_conformity(self):
            if (self.check_targetNetworkServerName_conformity()
                    and self.check_targetNetworkServerPort_conformity()
                    and self.check_targetNetworkServerClientsCount_conformity()
                    and self.check_targetNetworkServerIsRunning_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_target_from_instance(self, instance: NetworkServer):
        """
            method used for set target class and network server information from a NetworkServer instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(instance, NetworkServer):
                if self.set_target_from_networkServer(instance):
                    success = True

        return success

    def set_target_from_networkServer(self, targetNetworkServer: NetworkServer):
        """
            method used for set target class and network server information from a NetworkServer instance

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if isinstance(targetNetworkServer, NetworkServer):
                if targetNetworkServer.check_conformity():
                    if ClassEvent.set_target_from_instance(self, targetNetworkServer):
                        self.targetNetworkServerName = targetNetworkServer.networkServerName
                        self.targetNetworkServerPort = targetNetworkServer.networkServerPort
                        self.targetNetworkServerClientsCount = targetNetworkServer.networkServerClientsCount
                        self.targetNetworkServerIsRunning = targetNetworkServer.networkServerIsRunning
                        success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "targetNetworkServerName":
                        self.targetNetworkServerName = updateData[key]
                        success = True

                    elif key == "targetNetworkServerPort":
                        self.targetNetworkServerPort = updateData[key]
                        success = True

                    elif key == "targetNetworkServerClientsCount":
                        self.targetNetworkServerClientsCount = updateData[key]
                        success = True

                    elif key == "targetNetworkServerIsRunning":
                        self.targetNetworkServerIsRunning = updateData[key]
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
                    'targetNetworkServerName': self.targetNetworkServerName,
                    'targetNetworkServerPort': self.targetNetworkServerPort,
                    'targetNetworkServerClientsCount': self.targetNetworkServerClientsCount,
                    'targetNetworkServerIsRunning': self.targetNetworkServerIsRunning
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
                    self.targetNetworkServerName = data['targetNetworkServerName']
                    self.targetNetworkServerPort = data['targetNetworkServerPort']
                    self.targetNetworkServerClientsCount = data['targetNetworkServerClientsCount']
                    self.targetNetworkServerIsRunning = data['targetNetworkServerIsRunning']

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
                targetNetworkServerName: {self.targetNetworkServerName}\n\
                targetNetworkServerPort: {self.targetNetworkServerPort}\n\
                targetNetworkServerClientsCount: {self.targetNetworkServerClientsCount}\n\
                targetNetworkServerIsRunning: {self.targetNetworkServerIsRunning}\n")
        else:
            return NOT_CONFORM_TEXT
