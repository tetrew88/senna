"""extra import"""
import math

"""core imports"""
from classes.mainClass import *
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue

"""basic values"""
BASIC_DESCRIPTION = "instance of protocol device"
BASIC_CLASS_DESCRIPTION = "class mother of the classes which describe how a protocol speaks to a device: sleep, firmware, security..."

class ProtocolDevice(MainClass):
    """
        class mother of the classes which describe how a protocol speaks to a device: sleep, firmware, security...
            (it is not a device: the device says what it does, its ProtocolDevice only says what its protocol must know. A relay stays a Relay with Z-Wave, Bluetooth or wifi)
            (the address stays in the device, and the keys of the network stay in the program which controls it: they are never here)
            (there are no events for each protocol: the daughters use the ones of ProtocolDevice)

            example:
                class ZigbeeDevice(ProtocolDevice):    -> written by a mod
                    ...

                lamp = LightBulb(homeAutomationDeviceProtocolDevice=ProtocolDevice(protocolDeviceProtocolName="wifi", readOnly=False), readOnly=False)
                lamp.homeAutomationDeviceProtocolName   -> "wifi"

            heritage:
                MainClass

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

                protocolDeviceProtocolName: str
                protocolDeviceFirmwareVersion: str
                protocolDeviceIsListening: bool
                protocolDeviceWakeUpInterval: float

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

                protocol device informations:
                    protocolDeviceProtocolName: name of the protocol, the same as the one of the device, example: "zwave" (str)
                    protocolDeviceFirmwareVersion: version of the program of the device, given by its protocol, "" if it is unknown (str)
                    protocolDeviceIsListening: allow to know if the device always listens, False: it sleeps for save its battery, it only receives an order when it wakes up (bool)
                    protocolDeviceWakeUpInterval: duration in seconds between two wake ups of a device which sleeps, 0 if it is unknown or if it only wakes up when somebody uses it (float)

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
                    check_name_conformity: method used for check if a value can be a name: same rule as the names of a device (return: bool)
                    check_positive_number_conformity: method used for check if a value can be a duration: a number, 0 if it is unknown (return: bool)
                    check_protocol_name_conformity: method used for check if a value can be the name of the protocol, written again by the daughters: each one has only one protocol (return: bool ("" is accepted: the protocol is unknown))
                    check_device_address_conformity: method used for check if the protocol accepts an address, written again by the daughters which know their addresses (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProtocolDevice)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProtocolDevice)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProtocolDevice)

                check methods:
                    check_protocolDeviceProtocolName_conformity: method used for check the protocolDeviceProtocolName attribute conformity (return: bool)
                    check_protocolDeviceFirmwareVersion_conformity: method used for check the protocolDeviceFirmwareVersion attribute conformity (return: bool)
                    check_protocolDeviceIsListening_conformity: method used for check the protocolDeviceIsListening attribute conformity (return: bool)
                    check_protocolDeviceWakeUpInterval_conformity: method used for check the protocolDeviceWakeUpInterval attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                protocol methods:
                    is_secure: method used for know if the messages of the device are protected, written again by the daughters (return: bool (False if it is unknown))
                    wakes_up_alone: method used for know if the device sleeps and wakes up regularly, without the help of somebody (return: bool)
                    only_wakes_up_when_used: method used for know if the device sleeps until somebody uses it, a remote control for example: its silence is normal (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, protocolDeviceProtocolName: str = "", protocolDeviceFirmwareVersion: str = "", protocolDeviceIsListening: bool = True, protocolDeviceWakeUpInterval: float = 0.0, id: int = 0, readOnly: bool = True, classType: str = "ProtocolDevice", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProtocolDevice", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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

            if self.check_protocol_name_conformity(protocolDeviceProtocolName):
                if protocolDeviceFirmwareVersion == "" or self.check_name_conformity(protocolDeviceFirmwareVersion):
                    if self.check_attribute_type_conformity(protocolDeviceIsListening, bool):
                        if self.check_positive_number_conformity(protocolDeviceWakeUpInterval):
                            self._protocolDeviceProtocolName = protocolDeviceProtocolName
                            self._protocolDeviceFirmwareVersion = protocolDeviceFirmwareVersion
                            self._protocolDeviceIsListening = protocolDeviceIsListening
                            self._protocolDeviceWakeUpInterval = float(protocolDeviceWakeUpInterval)
                        else:
                            raise TypeError("protocolDeviceWakeUpInterval must be a positive number")
                    else:
                        raise TypeError("protocolDeviceIsListening must be bool")
                else:
                    raise TypeError("protocolDeviceFirmwareVersion must be a short text without invisible character")
            else:
                raise TypeError("protocolDeviceProtocolName must be the name of the protocol, a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be a name: same rule as the names of a device

                return:
                    bool
        """
        return HomeAutomationDeviceValue.check_name_conformity(name)

    @staticmethod
    def check_positive_number_conformity(value):
        """
            method used for check if a value can be a duration: a number, 0 if it is unknown

                return:
                    bool
        """
        return type(value) in (int, float) and math.isfinite(value) and value >= 0

    @staticmethod
    def check_protocol_name_conformity(protocolName):
        """
            method used for check if a value can be the name of the protocol, written again by the daughters: each one has only one protocol

                return:
                    bool ("" is accepted: the protocol is unknown)
        """
        return protocolName == "" or ProtocolDevice.check_name_conformity(protocolName)

    @staticmethod
    def check_device_address_conformity(address: str):
        """
            method used for check if the protocol accepts an address, written again by the daughters which know their addresses

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(address, str)

    ###Properties###
    @property
    def protocolDeviceProtocolName(self):
        return self._protocolDeviceProtocolName

    @protocolDeviceProtocolName.setter
    def protocolDeviceProtocolName(self, value):
        if self.readOnly == False:
            if self.check_protocol_name_conformity(value):
                self._protocolDeviceProtocolName = value
                self.update_update_informations()
            else:
                raise TypeError("protocolDeviceProtocolName must be the name of the protocol, a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolDeviceFirmwareVersion(self):
        return self._protocolDeviceFirmwareVersion

    @protocolDeviceFirmwareVersion.setter
    def protocolDeviceFirmwareVersion(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._protocolDeviceFirmwareVersion = value
                self.update_update_informations()
            else:
                raise TypeError("protocolDeviceFirmwareVersion must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolDeviceIsListening(self):
        return self._protocolDeviceIsListening

    @protocolDeviceIsListening.setter
    def protocolDeviceIsListening(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._protocolDeviceIsListening = value
                self.update_update_informations()
            else:
                raise TypeError("protocolDeviceIsListening must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolDeviceWakeUpInterval(self):
        return self._protocolDeviceWakeUpInterval

    @protocolDeviceWakeUpInterval.setter
    def protocolDeviceWakeUpInterval(self, value):
        if self.readOnly == False:
            if self.check_positive_number_conformity(value):
                self._protocolDeviceWakeUpInterval = float(value)
                self.update_update_informations()
            else:
                raise TypeError("protocolDeviceWakeUpInterval must be a positive number")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_protocolDeviceProtocolName_conformity(self):
        """
            method used for check the protocolDeviceProtocolName attribute conformity

                return:
                    bool
        """
        protocolDeviceProtocolNameIsConform = False

        if self.check_protocol_name_conformity(self.protocolDeviceProtocolName):
            protocolDeviceProtocolNameIsConform = True

        return protocolDeviceProtocolNameIsConform

    def check_protocolDeviceFirmwareVersion_conformity(self):
        """
            method used for check the protocolDeviceFirmwareVersion attribute conformity

                return:
                    bool
        """
        protocolDeviceFirmwareVersionIsConform = False

        if self.protocolDeviceFirmwareVersion == "" or self.check_name_conformity(self.protocolDeviceFirmwareVersion):
            protocolDeviceFirmwareVersionIsConform = True

        return protocolDeviceFirmwareVersionIsConform

    def check_protocolDeviceIsListening_conformity(self):
        """
            method used for check the protocolDeviceIsListening attribute conformity

                return:
                    bool
        """
        protocolDeviceIsListeningIsConform = False

        if self.check_attribute_type_conformity(self.protocolDeviceIsListening, bool):
            protocolDeviceIsListeningIsConform = True

        return protocolDeviceIsListeningIsConform

    def check_protocolDeviceWakeUpInterval_conformity(self):
        """
            method used for check the protocolDeviceWakeUpInterval attribute conformity

                return:
                    bool
        """
        protocolDeviceWakeUpIntervalIsConform = False

        if self.check_positive_number_conformity(self.protocolDeviceWakeUpInterval):
            protocolDeviceWakeUpIntervalIsConform = True

        return protocolDeviceWakeUpIntervalIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if self.check_protocolDeviceProtocolName_conformity() and self.check_protocolDeviceFirmwareVersion_conformity() and self.check_protocolDeviceIsListening_conformity() and self.check_protocolDeviceWakeUpInterval_conformity():
                attributesAreConform = True

        return attributesAreConform

    """protocol methods"""
    def is_secure(self):
        """
            method used for know if the messages of the device are protected, written again by the daughters

                return:
                    bool (False if it is unknown)
        """
        return False

    def wakes_up_alone(self):
        """
            method used for know if the device sleeps and wakes up regularly, without the help of somebody

                return:
                    bool
        """
        return self.protocolDeviceIsListening == False and self.protocolDeviceWakeUpInterval > 0

    def only_wakes_up_when_used(self):
        """
            method used for know if the device sleeps until somebody uses it, a remote control for example: its silence is normal

                return:
                    bool
        """
        return self.protocolDeviceIsListening == False and self.protocolDeviceWakeUpInterval == 0

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "protocolDeviceProtocolName":
                        self.protocolDeviceProtocolName = updateData[key]
                        success = True

                    elif key == "protocolDeviceFirmwareVersion":
                        self.protocolDeviceFirmwareVersion = updateData[key]
                        success = True

                    elif key == "protocolDeviceIsListening":
                        self.protocolDeviceIsListening = updateData[key]
                        success = True

                    elif key == "protocolDeviceWakeUpInterval":
                        self.protocolDeviceWakeUpInterval = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'protocolDeviceProtocolName': self.protocolDeviceProtocolName,
                    'protocolDeviceFirmwareVersion': self.protocolDeviceFirmwareVersion,
                    'protocolDeviceIsListening': self.protocolDeviceIsListening,
                    'protocolDeviceWakeUpInterval': self.protocolDeviceWakeUpInterval
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.protocolDeviceProtocolName = data['protocolDeviceProtocolName']
                    self.protocolDeviceFirmwareVersion = data['protocolDeviceFirmwareVersion']
                    self.protocolDeviceIsListening = data['protocolDeviceIsListening']
                    self.protocolDeviceWakeUpInterval = data['protocolDeviceWakeUpInterval']

                    if MainClass.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                protocolDeviceProtocolName: {self.protocolDeviceProtocolName}\n\
                protocolDeviceFirmwareVersion: {self.protocolDeviceFirmwareVersion}\n\
                protocolDeviceIsListening: {self.protocolDeviceIsListening}\n\
                protocolDeviceWakeUpInterval: {self.protocolDeviceWakeUpInterval}\n")
        else:
            return NOT_CONFORM_TEXT
