"""core imports"""
from globalValues import HOME_AUTOMATION_PROTOCOL_ZWAVE
from globalValues import MAX_ZWAVE_ENDPOINTS
from globalValues import MAX_ZWAVE_IDENTIFIER
from globalValues import MAX_ZWAVE_LONG_RANGE_NODE_ID
from globalValues import MAX_ZWAVE_NODE_ID
from globalValues import MIN_ZWAVE_LONG_RANGE_NODE_ID
from globalValues import ZWAVE_SECURITY_CLASSES
from globalValues import ZWAVE_SECURITY_NONE
from classes.homeAutomation.protocolDevices.protocolDevice import *

"""basic values"""
BASIC_DESCRIPTION = "instance of zwave device"
BASIC_CLASS_DESCRIPTION = "class which describes what the Z-Wave protocol must know about a device"

class ZwaveDevice(ProtocolDevice):
    """
        class which describes what the Z-Wave protocol must know about a device
            (the address of the device is its number in the Z-Wave network, its node id. For a MultiDevice, the address of each part is the number of its endpoint)

            example:
                remote = RemoteController(buttonsCount=4, homeAutomationDeviceAddress="12", homeAutomationDeviceProtocolDevice=ZwaveDevice(protocolDeviceIsListening=False), readOnly=False)
                remote.homeAutomationDeviceProtocolName                                 -> "zwave"
                remote.homeAutomationDeviceProtocolDevice.only_wakes_up_when_used()     -> True

            heritage:
                MainClass
                ProtocolDevice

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

                zwaveManufacturerId: int
                zwaveProductType: int
                zwaveProductId: int
                zwaveEndpointsCount: int
                zwaveSecurityClass: str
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

                zwave device informations:
                    zwaveManufacturerId: number of the manufacturer, 0 if it is unknown (int)
                    zwaveProductType: number of the type of product chosen by the manufacturer, 0 if it is unknown (int)
                    zwaveProductId: number of the product chosen by the manufacturer, the three numbers find the real model in a database, 0 if it is unknown (int)
                    zwaveEndpointsCount: number of endpoints of the device: the things that it can do separately, 0 for a simple device (int)
                    zwaveSecurityClass: security of the messages, see ZWAVE_SECURITY_CLASSES in globalValues, "" if it is unknown (str)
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
                    check_protocol_name_conformity: method used for check if a value is the name of the protocol: only Z-Wave (return: bool)
                    check_identifier_conformity: method used for check if a value can be a number of manufacturer, of type or of product (return: bool)
                    check_endpoints_count_conformity: method used for check if a value can be a number of endpoints (return: bool)
                    check_security_class_conformity: method used for check if a value can be the security of the messages (return: bool ("" is accepted: it is unknown))
                    get_node_id: method used for get the number of a device in the Z-Wave network from its address (return: int (None if it is not a Z-Wave address))
                    check_device_address_conformity: method used for check if a value is a Z-Wave address: the number of the device in the network (return: bool)
                    is_long_range_address: method used for know if an address is the one of a Z-Wave Long Range device: it speaks directly to the stick, without the help of the other devices (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ZwaveDevice)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ZwaveDevice)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ZwaveDevice)

                check methods:
                    check_zwaveManufacturerId_conformity: method used for check the zwaveManufacturerId attribute conformity (return: bool)
                    check_zwaveProductType_conformity: method used for check the zwaveProductType attribute conformity (return: bool)
                    check_zwaveProductId_conformity: method used for check the zwaveProductId attribute conformity (return: bool)
                    check_zwaveEndpointsCount_conformity: method used for check the zwaveEndpointsCount attribute conformity (return: bool)
                    check_zwaveSecurityClass_conformity: method used for check the zwaveSecurityClass attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                protocol methods:
                    is_secure: method used for know if the messages of the device are protected (return: bool (False if it is unknown))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, zwaveManufacturerId: int = 0, zwaveProductType: int = 0, zwaveProductId: int = 0, zwaveEndpointsCount: int = 0, zwaveSecurityClass: str = "", protocolDeviceProtocolName: str = HOME_AUTOMATION_PROTOCOL_ZWAVE, protocolDeviceFirmwareVersion: str = "", protocolDeviceIsListening: bool = True, protocolDeviceWakeUpInterval: float = 0.0, id: int = 0, readOnly: bool = True, classType: str = "ZwaveDevice", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ZwaveDevice", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ProtocolDevice.__init__(self,
                                    protocolDeviceProtocolName=protocolDeviceProtocolName,
                                    protocolDeviceFirmwareVersion=protocolDeviceFirmwareVersion,
                                    protocolDeviceIsListening=protocolDeviceIsListening,
                                    protocolDeviceWakeUpInterval=protocolDeviceWakeUpInterval,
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

            if self.check_identifier_conformity(zwaveManufacturerId):
                if self.check_identifier_conformity(zwaveProductType):
                    if self.check_identifier_conformity(zwaveProductId):
                        if self.check_endpoints_count_conformity(zwaveEndpointsCount):
                            if self.check_security_class_conformity(zwaveSecurityClass):
                                self._zwaveManufacturerId = zwaveManufacturerId
                                self._zwaveProductType = zwaveProductType
                                self._zwaveProductId = zwaveProductId
                                self._zwaveEndpointsCount = zwaveEndpointsCount
                                self._zwaveSecurityClass = zwaveSecurityClass
                            else:
                                raise TypeError("zwaveSecurityClass must be one of ZWAVE_SECURITY_CLASSES, or an empty text")
                        else:
                            raise TypeError(f"zwaveEndpointsCount must be an integer between 0 and {MAX_ZWAVE_ENDPOINTS}")
                    else:
                        raise TypeError(f"zwaveProductId must be an integer between 0 and {MAX_ZWAVE_IDENTIFIER}")
                else:
                    raise TypeError(f"zwaveProductType must be an integer between 0 and {MAX_ZWAVE_IDENTIFIER}")
            else:
                raise TypeError(f"zwaveManufacturerId must be an integer between 0 and {MAX_ZWAVE_IDENTIFIER}")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_protocol_name_conformity(protocolName):
        """
            method used for check if a value is the name of the protocol: only Z-Wave

                return:
                    bool
        """
        return protocolName == HOME_AUTOMATION_PROTOCOL_ZWAVE

    @staticmethod
    def check_identifier_conformity(identifier):
        """
            method used for check if a value can be a number of manufacturer, of type or of product

                return:
                    bool
        """
        return type(identifier) is int and 0 <= identifier <= MAX_ZWAVE_IDENTIFIER

    @staticmethod
    def check_endpoints_count_conformity(endpointsCount):
        """
            method used for check if a value can be a number of endpoints

                return:
                    bool
        """
        return type(endpointsCount) is int and 0 <= endpointsCount <= MAX_ZWAVE_ENDPOINTS

    @staticmethod
    def check_security_class_conformity(securityClass):
        """
            method used for check if a value can be the security of the messages

                return:
                    bool ("" is accepted: it is unknown)
        """
        return ProtocolDevice.check_attribute_type_conformity(securityClass, str) and securityClass in ["", *ZWAVE_SECURITY_CLASSES]

    @staticmethod
    def get_node_id(address: str):
        """
            method used for get the number of a device in the Z-Wave network from its address

                return:
                    int (None if it is not a Z-Wave address)
        """
        nodeId = None

        # isascii: isdecimal also accepts the digits of other alphabets. "012" is refused: it would be a second address of the device 12
        if ProtocolDevice.check_attribute_type_conformity(address, str) and address.isascii() and address.isdecimal() and address[0] != "0" and len(address) <= 4:
            number = int(address)

            if number <= MAX_ZWAVE_NODE_ID or MIN_ZWAVE_LONG_RANGE_NODE_ID <= number <= MAX_ZWAVE_LONG_RANGE_NODE_ID:
                nodeId = number

        return nodeId

    @staticmethod
    def check_device_address_conformity(address: str):
        """
            method used for check if a value is a Z-Wave address: the number of the device in the network

                return:
                    bool
        """
        return ZwaveDevice.get_node_id(address) is not None

    @staticmethod
    def is_long_range_address(address: str):
        """
            method used for know if an address is the one of a Z-Wave Long Range device: it speaks directly to the stick, without the help of the other devices

                return:
                    bool
        """
        nodeId = ZwaveDevice.get_node_id(address)

        return nodeId is not None and nodeId >= MIN_ZWAVE_LONG_RANGE_NODE_ID

    ###Properties###
    @property
    def zwaveManufacturerId(self):
        return self._zwaveManufacturerId

    @zwaveManufacturerId.setter
    def zwaveManufacturerId(self, value):
        if self.readOnly == False:
            if self.check_identifier_conformity(value):
                self._zwaveManufacturerId = value
                self.update_update_informations()
            else:
                raise TypeError(f"zwaveManufacturerId must be an integer between 0 and {MAX_ZWAVE_IDENTIFIER}")
        else:
            raise PermissionError("readOnly class")

    @property
    def zwaveProductType(self):
        return self._zwaveProductType

    @zwaveProductType.setter
    def zwaveProductType(self, value):
        if self.readOnly == False:
            if self.check_identifier_conformity(value):
                self._zwaveProductType = value
                self.update_update_informations()
            else:
                raise TypeError(f"zwaveProductType must be an integer between 0 and {MAX_ZWAVE_IDENTIFIER}")
        else:
            raise PermissionError("readOnly class")

    @property
    def zwaveProductId(self):
        return self._zwaveProductId

    @zwaveProductId.setter
    def zwaveProductId(self, value):
        if self.readOnly == False:
            if self.check_identifier_conformity(value):
                self._zwaveProductId = value
                self.update_update_informations()
            else:
                raise TypeError(f"zwaveProductId must be an integer between 0 and {MAX_ZWAVE_IDENTIFIER}")
        else:
            raise PermissionError("readOnly class")

    @property
    def zwaveEndpointsCount(self):
        return self._zwaveEndpointsCount

    @zwaveEndpointsCount.setter
    def zwaveEndpointsCount(self, value):
        if self.readOnly == False:
            if self.check_endpoints_count_conformity(value):
                self._zwaveEndpointsCount = value
                self.update_update_informations()
            else:
                raise TypeError(f"zwaveEndpointsCount must be an integer between 0 and {MAX_ZWAVE_ENDPOINTS}")
        else:
            raise PermissionError("readOnly class")

    @property
    def zwaveSecurityClass(self):
        return self._zwaveSecurityClass

    @zwaveSecurityClass.setter
    def zwaveSecurityClass(self, value):
        if self.readOnly == False:
            if self.check_security_class_conformity(value):
                self._zwaveSecurityClass = value
                self.update_update_informations()
            else:
                raise TypeError("zwaveSecurityClass must be one of ZWAVE_SECURITY_CLASSES, or an empty text")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_zwaveManufacturerId_conformity(self):
        """
            method used for check the zwaveManufacturerId attribute conformity

                return:
                    bool
        """
        zwaveManufacturerIdIsConform = False

        if self.check_identifier_conformity(self.zwaveManufacturerId):
            zwaveManufacturerIdIsConform = True

        return zwaveManufacturerIdIsConform

    def check_zwaveProductType_conformity(self):
        """
            method used for check the zwaveProductType attribute conformity

                return:
                    bool
        """
        zwaveProductTypeIsConform = False

        if self.check_identifier_conformity(self.zwaveProductType):
            zwaveProductTypeIsConform = True

        return zwaveProductTypeIsConform

    def check_zwaveProductId_conformity(self):
        """
            method used for check the zwaveProductId attribute conformity

                return:
                    bool
        """
        zwaveProductIdIsConform = False

        if self.check_identifier_conformity(self.zwaveProductId):
            zwaveProductIdIsConform = True

        return zwaveProductIdIsConform

    def check_zwaveEndpointsCount_conformity(self):
        """
            method used for check the zwaveEndpointsCount attribute conformity

                return:
                    bool
        """
        zwaveEndpointsCountIsConform = False

        if self.check_endpoints_count_conformity(self.zwaveEndpointsCount):
            zwaveEndpointsCountIsConform = True

        return zwaveEndpointsCountIsConform

    def check_zwaveSecurityClass_conformity(self):
        """
            method used for check the zwaveSecurityClass attribute conformity

                return:
                    bool
        """
        zwaveSecurityClassIsConform = False

        if self.check_security_class_conformity(self.zwaveSecurityClass):
            zwaveSecurityClassIsConform = True

        return zwaveSecurityClassIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ProtocolDevice.check_attributes_conformity(self):
            if self.check_zwaveManufacturerId_conformity() and self.check_zwaveProductType_conformity() and self.check_zwaveProductId_conformity() and self.check_zwaveEndpointsCount_conformity() and self.check_zwaveSecurityClass_conformity():
                attributesAreConform = True

        return attributesAreConform

    """protocol methods"""
    def is_secure(self):
        """
            method used for know if the messages of the device are protected

                return:
                    bool (False if it is unknown)
        """
        return self.zwaveSecurityClass not in ["", ZWAVE_SECURITY_NONE]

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
                    if key == "zwaveManufacturerId":
                        self.zwaveManufacturerId = updateData[key]
                        success = True

                    elif key == "zwaveProductType":
                        self.zwaveProductType = updateData[key]
                        success = True

                    elif key == "zwaveProductId":
                        self.zwaveProductId = updateData[key]
                        success = True

                    elif key == "zwaveEndpointsCount":
                        self.zwaveEndpointsCount = updateData[key]
                        success = True

                    elif key == "zwaveSecurityClass":
                        self.zwaveSecurityClass = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ProtocolDevice.update(self, updateData):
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
            superData = ProtocolDevice.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'zwaveManufacturerId': self.zwaveManufacturerId,
                    'zwaveProductType': self.zwaveProductType,
                    'zwaveProductId': self.zwaveProductId,
                    'zwaveEndpointsCount': self.zwaveEndpointsCount,
                    'zwaveSecurityClass': self.zwaveSecurityClass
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
                    self.zwaveManufacturerId = data['zwaveManufacturerId']
                    self.zwaveProductType = data['zwaveProductType']
                    self.zwaveProductId = data['zwaveProductId']
                    self.zwaveEndpointsCount = data['zwaveEndpointsCount']
                    self.zwaveSecurityClass = data['zwaveSecurityClass']

                    if ProtocolDevice.from_dict(self, data):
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
            return (f"{ProtocolDevice.__str__(self)}\
                zwaveManufacturerId: {self.zwaveManufacturerId}\n\
                zwaveProductType: {self.zwaveProductType}\n\
                zwaveProductId: {self.zwaveProductId}\n\
                zwaveEndpointsCount: {self.zwaveEndpointsCount}\n\
                zwaveSecurityClass: {self.zwaveSecurityClass}\n")
        else:
            return NOT_CONFORM_TEXT
