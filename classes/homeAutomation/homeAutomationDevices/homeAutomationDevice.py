"""extra import"""
from datetime import datetime, timezone

"""core imports"""
from globalValues import MAX_HOME_AUTOMATION_ADDRESS_LENGTH
from globalValues import MAX_HOME_AUTOMATION_NAME_LENGTH
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device"
BASIC_CLASS_DESCRIPTION = "class mother of all the devices of the domicile"

class HomeAutomationDevice(MainClass):
    """
        class mother of all the devices of the domicile (light, relay, socket...): it contains what they all have in common

            the class only describes the device, it never speaks to it:
                the program which controls the devices sends the orders with the protocol of the device (Z-Wave, relay, wifi...)
                a device can change its protocol without changing its class

            example, a relay which opens a door:
                relay = HomeAutomationDevice(homeAutomationDeviceName="relay of the entrance", homeAutomationDeviceRole=HOME_AUTOMATION_ROLE_DOOR_OPENING, homeAutomationDeviceProtocolName="gpio", homeAutomationDeviceAddress="17", readOnly=False)

                if relay.is_usable() and relay.has_role(HOME_AUTOMATION_ROLE_DOOR_OPENING):
                    ...

            example of mod, a pump which knows its flow:
                class GardenPump(HomeAutomationDevice):
                    @property
                    def flow(self):
                        return self.extraData.get("flow", 0)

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

                homeAutomationDeviceName: str
                homeAutomationDeviceRole: str
                homeAutomationDeviceDomicileId: str
                homeAutomationDevicePlaceId: str
                homeAutomationDeviceProtocolName: str
                homeAutomationDeviceAddress: str
                homeAutomationDeviceEngineName: str
                homeAutomationDeviceManufacturer: str
                homeAutomationDeviceModel: str
                homeAutomationDeviceIsReachable: bool
                homeAutomationDeviceLastSeenDatetime: datetime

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

                home automation device informations:
                    homeAutomationDeviceName: name of the device, chosen by the user, "" if it is unknown (str)
                    homeAutomationDeviceRole: what the device does in the domicile, for example a relay which opens a door, "" if it is unknown (str (see HOME_AUTOMATION_ROLES in globalValues, any other text is accepted))
                    homeAutomationDeviceDomicileId: identifier of the domicile where the device is (its uuid, not its attribute id), "" if it is unknown (str)
                    homeAutomationDevicePlaceId: identifier of the place where the device is, a room or an exterior (its uuid, not its attribute id), "" if it is unknown (str)

                    connection informations:
                        homeAutomationDeviceProtocolName: name of the protocol used for speak to the device, "" if it is unknown (str)
                        homeAutomationDeviceAddress: address of the device in its protocol (number of a node, pin of a relay, ip address...), "" if it is unknown, it is never written in an event (str)
                        homeAutomationDeviceEngineName: name on the network of the program which controls the device, "" if it is unknown (str)

                    material informations:
                        homeAutomationDeviceManufacturer: manufacturer of the device, "" if it is unknown (str)
                        homeAutomationDeviceModel: model of the device, "" if it is unknown (str)

                    reachability informations:
                        homeAutomationDeviceIsReachable: allow to know if the device answers, False as long as it has not been seen (bool)
                        homeAutomationDeviceLastSeenDatetime: datetime of the last answer of the device, in UTC (datetime (None: never seen))
                        homeAutomationDeviceLastSeenDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str ("": never seen)) (readonly)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active, the user can disable a device without removing it (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    check_name_conformity: method used for check if a value can be a name of the device: its role, its protocol, its model... (return: bool)
                    check_address_conformity: method used for check if a value can be the address of a device (return: bool)
                    convert_device_datetime: method used for convert a datetime of the device in UTC (return: datetime (None if the datetime is unknown))
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDevice)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDevice)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDevice)

                check methods:
                    check_homeAutomationDeviceName_conformity: method used for check the conformity of the homeAutomationDeviceName attribute (return: bool)
                    check_homeAutomationDeviceRole_conformity: method used for check the conformity of the homeAutomationDeviceRole attribute (return: bool)
                    check_homeAutomationDeviceDomicileId_conformity: method used for check the conformity of the homeAutomationDeviceDomicileId attribute (return: bool)
                    check_homeAutomationDevicePlaceId_conformity: method used for check the conformity of the homeAutomationDevicePlaceId attribute (return: bool)
                    check_homeAutomationDeviceProtocolName_conformity: method used for check the conformity of the homeAutomationDeviceProtocolName attribute (return: bool)
                    check_homeAutomationDeviceAddress_conformity: method used for check the conformity of the homeAutomationDeviceAddress attribute (return: bool)
                    check_homeAutomationDeviceEngineName_conformity: method used for check the conformity of the homeAutomationDeviceEngineName attribute (return: bool)
                    check_homeAutomationDeviceManufacturer_conformity: method used for check the conformity of the homeAutomationDeviceManufacturer attribute (return: bool)
                    check_homeAutomationDeviceModel_conformity: method used for check the conformity of the homeAutomationDeviceModel attribute (return: bool)
                    check_homeAutomationDeviceIsReachable_conformity: method used for check the conformity of the homeAutomationDeviceIsReachable attribute (return: bool)
                    check_homeAutomationDeviceLastSeenDatetime_conformity: method used for check the conformity of the homeAutomationDeviceLastSeenDatetime attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                state methods:
                    is_usable: method used for know if an order can be sent to the device: it is active and it answers (return: bool)
                    has_role: method used for know if the device has a role (return: bool)

                reachability methods:
                    set_reachable: method used for note that the device answers, now (return: bool (False if the class is locked))
                    set_unreachable: method used for note that the device does not answer anymore (return: bool (False if the class is locked))

                restore methods:
                    restore_informations: method used for restore the saved datetime of the device, called by __init_from_dict__ (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a name can be used by two devices, for example in two places: only the uuid identifies a device)
            (the domicile and the place are found with their uuid: two domiciles can have the same id, and a place keeps its devices when its name changes)
            (a locked class does not change anymore: it does not follow the state of the device)
    """

    def __init__(self, homeAutomationDeviceName: str = "", homeAutomationDeviceRole: str = "", homeAutomationDeviceDomicileId: str = "", homeAutomationDevicePlaceId: str = "", homeAutomationDeviceProtocolName: str = "", homeAutomationDeviceAddress: str = "", homeAutomationDeviceEngineName: str = "", homeAutomationDeviceManufacturer: str = "", homeAutomationDeviceModel: str = "", homeAutomationDeviceIsReachable: bool = False, homeAutomationDeviceLastSeenDatetime: datetime = None, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDevice", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDevice", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if homeAutomationDeviceName == "" or self.check_name_conformity(homeAutomationDeviceName):
                if homeAutomationDeviceRole == "" or self.check_name_conformity(homeAutomationDeviceRole):
                    if homeAutomationDeviceDomicileId == "" or self.check_name_conformity(homeAutomationDeviceDomicileId):
                        if homeAutomationDevicePlaceId == "" or self.check_name_conformity(homeAutomationDevicePlaceId):
                            if homeAutomationDeviceProtocolName == "" or self.check_name_conformity(homeAutomationDeviceProtocolName):
                                if homeAutomationDeviceAddress == "" or self.check_address_conformity(homeAutomationDeviceAddress):
                                    if homeAutomationDeviceEngineName == "" or self.check_name_conformity(homeAutomationDeviceEngineName):
                                        if homeAutomationDeviceManufacturer == "" or self.check_name_conformity(homeAutomationDeviceManufacturer):
                                            if homeAutomationDeviceModel == "" or self.check_name_conformity(homeAutomationDeviceModel):
                                                if self.check_attribute_type_conformity(homeAutomationDeviceIsReachable, bool):
                                                    if homeAutomationDeviceLastSeenDatetime is None or self.check_attribute_type_conformity(homeAutomationDeviceLastSeenDatetime, datetime):
                                                        self._homeAutomationDeviceName = homeAutomationDeviceName
                                                        self._homeAutomationDeviceRole = homeAutomationDeviceRole
                                                        self._homeAutomationDeviceDomicileId = homeAutomationDeviceDomicileId
                                                        self._homeAutomationDevicePlaceId = homeAutomationDevicePlaceId
                                                        self._homeAutomationDeviceProtocolName = homeAutomationDeviceProtocolName
                                                        self._homeAutomationDeviceAddress = homeAutomationDeviceAddress
                                                        self._homeAutomationDeviceEngineName = homeAutomationDeviceEngineName
                                                        self._homeAutomationDeviceManufacturer = homeAutomationDeviceManufacturer
                                                        self._homeAutomationDeviceModel = homeAutomationDeviceModel
                                                        self._homeAutomationDeviceIsReachable = homeAutomationDeviceIsReachable
                                                        self._homeAutomationDeviceLastSeenDatetime = self.convert_device_datetime(homeAutomationDeviceLastSeenDatetime)
                                                    else:
                                                        raise TypeError("homeAutomationDeviceLastSeenDatetime must be datetime or None")
                                                else:
                                                    raise TypeError("homeAutomationDeviceIsReachable must be bool")
                                            else:
                                                raise TypeError("homeAutomationDeviceModel must be a short text without invisible character")
                                        else:
                                            raise TypeError("homeAutomationDeviceManufacturer must be a short text without invisible character")
                                    else:
                                        raise TypeError("homeAutomationDeviceEngineName must be a short text without invisible character")
                                else:
                                    raise TypeError("homeAutomationDeviceAddress must be a short text without invisible character")
                            else:
                                raise TypeError("homeAutomationDeviceProtocolName must be a short text without invisible character")
                        else:
                            raise TypeError("homeAutomationDevicePlaceId must be a short text without invisible character")
                    else:
                        raise TypeError("homeAutomationDeviceDomicileId must be a short text without invisible character")
                else:
                    raise TypeError("homeAutomationDeviceRole must be a short text without invisible character")
            else:
                raise TypeError("homeAutomationDeviceName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be a name of the device (its role, its protocol, its model...): a text of 1 to 100 visible characters
            (the names are written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_HOME_AUTOMATION_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_address_conformity(address):
        """
            method used for check if a value can be the address of a device: a text of 1 to 200 visible characters
            (each protocol has its own addresses: only the protocol knows if the address exists)

                return:
                    bool
        """
        addressIsConform = False

        if MainClass.check_attribute_type_conformity(address, str):
            if 0 < len(address) <= MAX_HOME_AUTOMATION_ADDRESS_LENGTH and address.isprintable() and address.strip() == address:
                addressIsConform = True

        return addressIsConform

    @staticmethod
    def convert_device_datetime(value: datetime):
        """
            method used for convert a datetime of the device in UTC, a datetime without timezone is in the local time of the computer

                return:
                    datetime (None if the datetime is unknown)
        """
        utcDatetime = None

        if value is not None:
            utcDatetime = MainClass.get_utc_datetime(value)

            if utcDatetime is None:
                raise ValueError("homeAutomationDeviceLastSeenDatetime is out of the dates known by python")

        return utcDatetime

    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (a datetime can be unknown: its text is then empty, restore_informations reads it)

                return:
                    list(str)
        """
        return ["homeAutomationDeviceLastSeenDatetime"]

    ###Properties###
    @property
    def homeAutomationDeviceName(self):
        return self._homeAutomationDeviceName

    @homeAutomationDeviceName.setter
    def homeAutomationDeviceName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._homeAutomationDeviceName = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceRole(self):
        return self._homeAutomationDeviceRole

    @homeAutomationDeviceRole.setter
    def homeAutomationDeviceRole(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._homeAutomationDeviceRole = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceRole must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceDomicileId(self):
        return self._homeAutomationDeviceDomicileId

    @homeAutomationDeviceDomicileId.setter
    def homeAutomationDeviceDomicileId(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._homeAutomationDeviceDomicileId = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceDomicileId must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDevicePlaceId(self):
        return self._homeAutomationDevicePlaceId

    @homeAutomationDevicePlaceId.setter
    def homeAutomationDevicePlaceId(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._homeAutomationDevicePlaceId = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDevicePlaceId must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceProtocolName(self):
        return self._homeAutomationDeviceProtocolName

    @homeAutomationDeviceProtocolName.setter
    def homeAutomationDeviceProtocolName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._homeAutomationDeviceProtocolName = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceProtocolName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceAddress(self):
        return self._homeAutomationDeviceAddress

    @homeAutomationDeviceAddress.setter
    def homeAutomationDeviceAddress(self, value):
        if self.readOnly == False:
            if value == "" or self.check_address_conformity(value):
                self._homeAutomationDeviceAddress = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceAddress must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceEngineName(self):
        return self._homeAutomationDeviceEngineName

    @homeAutomationDeviceEngineName.setter
    def homeAutomationDeviceEngineName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._homeAutomationDeviceEngineName = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceEngineName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceManufacturer(self):
        return self._homeAutomationDeviceManufacturer

    @homeAutomationDeviceManufacturer.setter
    def homeAutomationDeviceManufacturer(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._homeAutomationDeviceManufacturer = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceManufacturer must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceModel(self):
        return self._homeAutomationDeviceModel

    @homeAutomationDeviceModel.setter
    def homeAutomationDeviceModel(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._homeAutomationDeviceModel = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceModel must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceIsReachable(self):
        return self._homeAutomationDeviceIsReachable

    @homeAutomationDeviceIsReachable.setter
    def homeAutomationDeviceIsReachable(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._homeAutomationDeviceIsReachable = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceIsReachable must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceLastSeenDatetime(self):
        return self._homeAutomationDeviceLastSeenDatetime

    @homeAutomationDeviceLastSeenDatetime.setter
    def homeAutomationDeviceLastSeenDatetime(self, value):
        if self.readOnly == False:
            if value is None or self.check_attribute_type_conformity(value, datetime):
                self._homeAutomationDeviceLastSeenDatetime = self.convert_device_datetime(value)
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceLastSeenDatetime must be datetime or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceLastSeenDatetimeIsoFormat(self):
        isoFormat = ""

        if self.homeAutomationDeviceLastSeenDatetime is not None:
            isoFormat = self.homeAutomationDeviceLastSeenDatetime.isoformat()

        return isoFormat

    @homeAutomationDeviceLastSeenDatetimeIsoFormat.setter
    def homeAutomationDeviceLastSeenDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_homeAutomationDeviceName_conformity(self):
        """
            method used for check the homeAutomationDeviceName attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceNameIsConform = False

        if self.homeAutomationDeviceName == "" or self.check_name_conformity(self.homeAutomationDeviceName):
            homeAutomationDeviceNameIsConform = True

        return homeAutomationDeviceNameIsConform

    def check_homeAutomationDeviceRole_conformity(self):
        """
            method used for check the homeAutomationDeviceRole attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceRoleIsConform = False

        if self.homeAutomationDeviceRole == "" or self.check_name_conformity(self.homeAutomationDeviceRole):
            homeAutomationDeviceRoleIsConform = True

        return homeAutomationDeviceRoleIsConform

    def check_homeAutomationDeviceDomicileId_conformity(self):
        """
            method used for check the homeAutomationDeviceDomicileId attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceDomicileIdIsConform = False

        if self.homeAutomationDeviceDomicileId == "" or self.check_name_conformity(self.homeAutomationDeviceDomicileId):
            homeAutomationDeviceDomicileIdIsConform = True

        return homeAutomationDeviceDomicileIdIsConform

    def check_homeAutomationDevicePlaceId_conformity(self):
        """
            method used for check the homeAutomationDevicePlaceId attribute conformity

                return:
                    bool
        """
        homeAutomationDevicePlaceIdIsConform = False

        if self.homeAutomationDevicePlaceId == "" or self.check_name_conformity(self.homeAutomationDevicePlaceId):
            homeAutomationDevicePlaceIdIsConform = True

        return homeAutomationDevicePlaceIdIsConform

    def check_homeAutomationDeviceProtocolName_conformity(self):
        """
            method used for check the homeAutomationDeviceProtocolName attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceProtocolNameIsConform = False

        if self.homeAutomationDeviceProtocolName == "" or self.check_name_conformity(self.homeAutomationDeviceProtocolName):
            homeAutomationDeviceProtocolNameIsConform = True

        return homeAutomationDeviceProtocolNameIsConform

    def check_homeAutomationDeviceAddress_conformity(self):
        """
            method used for check the homeAutomationDeviceAddress attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceAddressIsConform = False

        if self.homeAutomationDeviceAddress == "" or self.check_address_conformity(self.homeAutomationDeviceAddress):
            homeAutomationDeviceAddressIsConform = True

        return homeAutomationDeviceAddressIsConform

    def check_homeAutomationDeviceEngineName_conformity(self):
        """
            method used for check the homeAutomationDeviceEngineName attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceEngineNameIsConform = False

        if self.homeAutomationDeviceEngineName == "" or self.check_name_conformity(self.homeAutomationDeviceEngineName):
            homeAutomationDeviceEngineNameIsConform = True

        return homeAutomationDeviceEngineNameIsConform

    def check_homeAutomationDeviceManufacturer_conformity(self):
        """
            method used for check the homeAutomationDeviceManufacturer attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceManufacturerIsConform = False

        if self.homeAutomationDeviceManufacturer == "" or self.check_name_conformity(self.homeAutomationDeviceManufacturer):
            homeAutomationDeviceManufacturerIsConform = True

        return homeAutomationDeviceManufacturerIsConform

    def check_homeAutomationDeviceModel_conformity(self):
        """
            method used for check the homeAutomationDeviceModel attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceModelIsConform = False

        if self.homeAutomationDeviceModel == "" or self.check_name_conformity(self.homeAutomationDeviceModel):
            homeAutomationDeviceModelIsConform = True

        return homeAutomationDeviceModelIsConform

    def check_homeAutomationDeviceIsReachable_conformity(self):
        """
            method used for check the homeAutomationDeviceIsReachable attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceIsReachableIsConform = False

        if self.check_attribute_type_conformity(self.homeAutomationDeviceIsReachable, bool):
            homeAutomationDeviceIsReachableIsConform = True

        return homeAutomationDeviceIsReachableIsConform

    def check_homeAutomationDeviceLastSeenDatetime_conformity(self):
        """
            method used for check the homeAutomationDeviceLastSeenDatetime attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceLastSeenDatetimeIsConform = False

        if self.homeAutomationDeviceLastSeenDatetime is None or self.check_attribute_type_conformity(self.homeAutomationDeviceLastSeenDatetime, datetime):
            homeAutomationDeviceLastSeenDatetimeIsConform = True

        return homeAutomationDeviceLastSeenDatetimeIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_homeAutomationDeviceName_conformity() and self.check_homeAutomationDeviceRole_conformity()
                    and self.check_homeAutomationDeviceDomicileId_conformity() and self.check_homeAutomationDevicePlaceId_conformity()
                    and self.check_homeAutomationDeviceProtocolName_conformity() and self.check_homeAutomationDeviceAddress_conformity()
                    and self.check_homeAutomationDeviceEngineName_conformity() and self.check_homeAutomationDeviceManufacturer_conformity()
                    and self.check_homeAutomationDeviceModel_conformity() and self.check_homeAutomationDeviceIsReachable_conformity()
                    and self.check_homeAutomationDeviceLastSeenDatetime_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """state methods"""
    def is_usable(self):
        """
            method used for know if an order can be sent to the device: it is active and it answers

                return:
                    bool
        """
        return self.isActive and self.homeAutomationDeviceIsReachable

    def has_role(self, role: str):
        """
            method used for know if the device has a role

                example:
                    device.has_role(HOME_AUTOMATION_ROLE_DOOR_OPENING)

                return:
                    bool (False if the role of the device is unknown)
        """
        return self.homeAutomationDeviceRole != "" and self.homeAutomationDeviceRole == role

    """reachability methods"""
    def set_reachable(self):
        """
            method used for note that the device answers, now

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            self.homeAutomationDeviceIsReachable = True
            self.homeAutomationDeviceLastSeenDatetime = datetime.now(timezone.utc)
            success = True

        return success

    def set_unreachable(self):
        """
            method used for note that the device does not answer anymore: the datetime of its last answer is kept

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            self.homeAutomationDeviceIsReachable = False
            success = True

        return success

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the saved datetime of the device, called by __init_from_dict__ after the creation of the class

                return:
                    bool
        """
        lastSeenDatetime = None
        isoFormat = data["homeAutomationDeviceLastSeenDatetimeIsoFormat"]

        if self.check_attribute_type_conformity(isoFormat, str) == False:
            raise TypeError("homeAutomationDeviceLastSeenDatetimeIsoFormat must be str")

        if isoFormat != "":
            lastSeenDatetime = self.get_utc_datetime_from_iso_format(isoFormat)

        self._homeAutomationDeviceLastSeenDatetime = lastSeenDatetime

        return True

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
                    if key == "homeAutomationDeviceName":
                        self.homeAutomationDeviceName = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceRole":
                        self.homeAutomationDeviceRole = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceDomicileId":
                        self.homeAutomationDeviceDomicileId = updateData[key]
                        success = True

                    elif key == "homeAutomationDevicePlaceId":
                        self.homeAutomationDevicePlaceId = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceProtocolName":
                        self.homeAutomationDeviceProtocolName = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceAddress":
                        self.homeAutomationDeviceAddress = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceEngineName":
                        self.homeAutomationDeviceEngineName = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceManufacturer":
                        self.homeAutomationDeviceManufacturer = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceModel":
                        self.homeAutomationDeviceModel = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceIsReachable":
                        self.homeAutomationDeviceIsReachable = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceLastSeenDatetime":
                        self.homeAutomationDeviceLastSeenDatetime = updateData[key]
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
                    'homeAutomationDeviceName': self.homeAutomationDeviceName,
                    'homeAutomationDeviceRole': self.homeAutomationDeviceRole,
                    'homeAutomationDeviceDomicileId': self.homeAutomationDeviceDomicileId,
                    'homeAutomationDevicePlaceId': self.homeAutomationDevicePlaceId,
                    'homeAutomationDeviceProtocolName': self.homeAutomationDeviceProtocolName,
                    'homeAutomationDeviceAddress': self.homeAutomationDeviceAddress,
                    'homeAutomationDeviceEngineName': self.homeAutomationDeviceEngineName,
                    'homeAutomationDeviceManufacturer': self.homeAutomationDeviceManufacturer,
                    'homeAutomationDeviceModel': self.homeAutomationDeviceModel,
                    'homeAutomationDeviceIsReachable': self.homeAutomationDeviceIsReachable,
                    'homeAutomationDeviceLastSeenDatetimeIsoFormat': self.homeAutomationDeviceLastSeenDatetimeIsoFormat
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
                    self.homeAutomationDeviceName = data['homeAutomationDeviceName']
                    self.homeAutomationDeviceRole = data['homeAutomationDeviceRole']
                    self.homeAutomationDeviceDomicileId = data['homeAutomationDeviceDomicileId']
                    self.homeAutomationDevicePlaceId = data['homeAutomationDevicePlaceId']
                    self.homeAutomationDeviceProtocolName = data['homeAutomationDeviceProtocolName']
                    self.homeAutomationDeviceAddress = data['homeAutomationDeviceAddress']
                    self.homeAutomationDeviceEngineName = data['homeAutomationDeviceEngineName']
                    self.homeAutomationDeviceManufacturer = data['homeAutomationDeviceManufacturer']
                    self.homeAutomationDeviceModel = data['homeAutomationDeviceModel']
                    self.homeAutomationDeviceIsReachable = data['homeAutomationDeviceIsReachable']
                    self.restore_informations(data)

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
            (the address is not written)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                homeAutomationDeviceName: {self.homeAutomationDeviceName}\n\
                homeAutomationDeviceRole: {self.homeAutomationDeviceRole}\n\
                homeAutomationDeviceDomicileId: {self.homeAutomationDeviceDomicileId}\n\
                homeAutomationDevicePlaceId: {self.homeAutomationDevicePlaceId}\n\
                homeAutomationDeviceProtocolName: {self.homeAutomationDeviceProtocolName}\n\
                homeAutomationDeviceEngineName: {self.homeAutomationDeviceEngineName}\n\
                homeAutomationDeviceManufacturer: {self.homeAutomationDeviceManufacturer}\n\
                homeAutomationDeviceModel: {self.homeAutomationDeviceModel}\n\
                homeAutomationDeviceIsReachable: {self.homeAutomationDeviceIsReachable}\n\
                homeAutomationDeviceLastSeenDatetimeIsoFormat: {self.homeAutomationDeviceLastSeenDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT
