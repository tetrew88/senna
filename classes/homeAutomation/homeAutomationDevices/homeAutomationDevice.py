"""extra import"""
import copy
import math
from datetime import datetime, timezone

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLES
from globalValues import HOME_AUTOMATION_ROLES_RIGHTS
from globalValues import MAX_HOME_AUTOMATION_ADDRESS_LENGTH
from globalValues import MAX_HOME_AUTOMATION_NAME_LENGTH
from globalValues import USER_RIGHT_CONTROL_DEVICES
from classes.mainClass import *
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import HomeAutomationDeviceBooleanValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceChoiceValue import HomeAutomationDeviceChoiceValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceColorValue import HomeAutomationDeviceColorValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceTextValue import HomeAutomationDeviceTextValue
from classes.homeAutomation.protocolDevices.protocolDevice import ProtocolDevice
from classes.homeAutomation.protocolDevices.zwaveDevice import ZwaveDevice

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device"
BASIC_CLASS_DESCRIPTION = "class mother of all the devices of the domicile"

# classes of values written in the core (the other ones come from the mods)
CORE_VALUES_CLASSES = (HomeAutomationDeviceValue, HomeAutomationDeviceBooleanValue, HomeAutomationDeviceNumberValue, HomeAutomationDeviceChoiceValue, HomeAutomationDeviceColorValue, HomeAutomationDeviceTextValue)

# classes which describe how a protocol speaks to a device, written in the core (the other ones come from the mods)
CORE_PROTOCOL_DEVICES_CLASSES = (ProtocolDevice, ZwaveDevice)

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

            example, a lamp whose brightness can be changed:
                lamp = HomeAutomationDevice(homeAutomationDeviceName="ceiling", readOnly=False)
                lamp.add_value(HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="brightness", homeAutomationDeviceNumberValueMinimum=0, homeAutomationDeviceNumberValueMaximum=99, homeAutomationDeviceValueIsWritable=True, readOnly=False))

                lamp.request_value("brightness", 50)    -> asked by the user
                lamp.get_waiting_values()               -> read by the protocol, which sends them to the lamp
                lamp.confirm_value("brightness", 50)    -> the lamp has answered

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
                homeAutomationDeviceValues: list
                homeAutomationDeviceProtocolDevice: ProtocolDevice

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

                    values informations:
                        homeAutomationDeviceValues: values of the device (brightness, color, internal settings...), in the order of their addition, the list is a copy: use add_value and remove_value for change it (list(HomeAutomationDeviceValue))

                    protocol informations:
                        homeAutomationDeviceProtocolDevice: what is only useful to the protocol of the device: sleep, firmware, security... (ProtocolDevice, or a daughter like ZwaveDevice (None: nothing is known))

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
                    check_values_conformity: method used for check if a value is a list of conform HomeAutomationDeviceValue, with different keys (return: bool)
                    check_positive_number_conformity: method used for check if a value can be a size or a duration of the device (return: bool)
                    create_basic_values: method used for create the values that all the devices of the class have, written again by the daughters (return: list(HomeAutomationDeviceValue))
                    add_missing_values: method used for complete a list of values with the basic ones that it does not have (return: list(HomeAutomationDeviceValue))
                    get_value_class: method used for get a class of value from its name (return: class (None if the name is unknown))
                    get_protocol_device_class: method used for get a class of ProtocolDevice from its name (return: class (None if the name is unknown))
                    get_value_classes_names: method used for get the name of the class of a value, then the names of its mothers (return: list(str))
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))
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
                    check_homeAutomationDeviceValues_conformity: method used for check the conformity of the homeAutomationDeviceValues attribute (return: bool)
                    check_homeAutomationDeviceProtocolDevice_conformity: method used for check the conformity of the homeAutomationDeviceProtocolDevice attribute (return: bool)
                    check_protocol_device_conformity: method used for check if a ProtocolDevice can describe this device: same protocol, and an address that the protocol accepts (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                state methods:
                    is_usable: method used for know if an order can be sent to the device: it is active and it answers (return: bool)
                    has_role: method used for know if the device has a role (return: bool)
                    get_control_right: method used for get the right that a user needs for give an order to the device, chosen by its role (return: str (see USER_RIGHTS in globalValues))
                    get_state_events: method used by HomeAutomationDeviceManager for know which other events describe the change of a content (return: list(str))
                    is_momentary_value: method used by HomeAutomationDeviceManager for know if a value is an action and not a state, a button pressed for example (return: bool)

                have methods:
                    have_value: method used for check if the device has a value (return: bool)

                get methods:
                    get_value: method used for get a value from its key (return: HomeAutomationDeviceValue (None if the device does not have it))
                    get_writable_values: method used for get the values that the user can change (return: list(HomeAutomationDeviceValue))
                    get_waiting_values: method used for get the values asked and not yet confirmed by the device (return: list(HomeAutomationDeviceValue))
                    get_attributes_values: method used for get the attributes that the user can change, written like values: the same page can show both, written again by the daughters (return: list(HomeAutomationDeviceValue))
                    create_text_attribute: method used by get_attributes_values for describe an attribute which is a short text (return: HomeAutomationDeviceTextValue)
                    create_number_attribute: method used by get_attributes_values for describe an attribute which is a positive number (return: HomeAutomationDeviceNumberValue)
                    create_choice_attribute: method used by get_attributes_values for describe an attribute chosen in a list (return: HomeAutomationDeviceChoiceValue)
                    get_values_contents: method used for get the contents of all the values, the secret ones are hidden (return: dict)

                add methods:
                    add_value: method used for add a value at the end of the values (return: bool)

                remove methods:
                    remove_value: method used for remove a value from its key (return: bool)

                request methods:
                    request_value: method used for ask a new content for a value of the device (return: bool)
                    cancel_request: method used for forget the content asked for a value of the device (return: bool)
                    confirm_value: method used for note the content of a value given by the device (return: bool)

                reachability methods:
                    set_reachable: method used for note that the device answers, now (return: bool (False if the class is locked))
                    set_unreachable: method used for note that the device does not answer anymore (return: bool (False if the class is locked))

                protocol methods:
                    link_protocol_device: method used for write the ProtocolDevice of the device: a device without protocol takes its protocol (return: None)
                    get_protocol_device_record: method used by to_dict for get the ProtocolDevice and the names of its classes (return: dict (None if there is no ProtocolDevice))

                restore methods:
                    restore_informations: method used for restore the saved datetime and the saved values of the device, called by __init_from_dict__ (return: bool)
                    restore_protocol_device: method used for build again the ProtocolDevice from its record (return: bool)
                    restore_values: method used for build again the values from their data (return: bool)
                    restore_value: method used for build again one value, with the first of its classes which is known (return: HomeAutomationDeviceValue)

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
            (a locked device gives copies of its values: a change of a copy has no effect on the device)
            (a value has its own readOnly: a locked value can not be asked, even if the device is not locked)
    """

    def __init__(self, homeAutomationDeviceName: str = "", homeAutomationDeviceRole: str = "", homeAutomationDeviceDomicileId: str = "", homeAutomationDevicePlaceId: str = "", homeAutomationDeviceProtocolName: str = "", homeAutomationDeviceAddress: str = "", homeAutomationDeviceEngineName: str = "", homeAutomationDeviceManufacturer: str = "", homeAutomationDeviceModel: str = "", homeAutomationDeviceIsReachable: bool = False, homeAutomationDeviceLastSeenDatetime: datetime = None, homeAutomationDeviceValues: list = None, homeAutomationDeviceProtocolDevice: ProtocolDevice = None, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDevice", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDevice", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if homeAutomationDeviceValues is None:
                homeAutomationDeviceValues = []

            # values of the class (none for this mother): the ones given in the list are kept
            homeAutomationDeviceValues = self.add_missing_values(homeAutomationDeviceValues, self.create_basic_values())

            if self.check_values_conformity(homeAutomationDeviceValues) == False:
                raise TypeError("homeAutomationDeviceValues must be list of conform HomeAutomationDeviceValue with different keys")

            # copy: the list given can be changed later without effect on the device
            self._homeAutomationDeviceValues = homeAutomationDeviceValues.copy()

            # classes not found when the device was loaded: {uuid of the value: names of the class and of its mothers}
            self._unknownValuesClasses = {}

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

            # last attribute: it must agree with the protocol and with the address of the device
            self._homeAutomationDeviceProtocolDevice = None
            self._unknownProtocolDeviceRecord = {}

            if self.check_protocol_device_conformity(homeAutomationDeviceProtocolDevice):
                self.link_protocol_device(homeAutomationDeviceProtocolDevice)
            else:
                raise TypeError("homeAutomationDeviceProtocolDevice must be None or a conform ProtocolDevice of the protocol of the device")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be a name of the device (its role, its protocol, its model...): same rule as the name of a value

                return:
                    bool
        """
        return HomeAutomationDeviceValue.check_name_conformity(name)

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
    def check_values_conformity(values):
        """
            method used for check if a value is a list of conform HomeAutomationDeviceValue, each one with its own key

                return:
                    bool
        """
        valuesAreConform = False
        keys = []

        if MainClass.check_attribute_type_conformity(values, list):
            valuesAreConform = True

            # only one bad value is enough for refuse the list
            for value in values:
                if (MainClass.check_attribute_type_conformity(value, HomeAutomationDeviceValue)
                        and value.check_conformity()
                        and value.homeAutomationDeviceValueKey != ""
                        and value.homeAutomationDeviceValueKey not in keys):
                    keys.append(value.homeAutomationDeviceValueKey)
                else:
                    valuesAreConform = False
                    break

        return valuesAreConform

    @staticmethod
    def check_positive_number_conformity(value):
        """
            method used for check if a value can be a size or a duration of the device: a number, 0 if it is unknown or not used
            (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        return type(value) in (int, float) and math.isfinite(value) and value >= 0

    @staticmethod
    def create_basic_values():
        """
            method used for create the values that all the devices of the class have, written again by the daughters
            (a value that a real device does not have can be removed with remove_value)

                example of mod:
                    class GardenPump(OnOffControllableDevice):
                        @staticmethod
                        def create_basic_values():
                            return OnOffControllableDevice.create_basic_values() + [HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="flow", readOnly=False)]

                return:
                    list(HomeAutomationDeviceValue)
        """
        return []

    @staticmethod
    def add_missing_values(values: list, basicValues: list):
        """
            method used for complete a list of values: a basic value is only added if the list does not have its key yet
            (the lists given are not modified)

                return:
                    list(HomeAutomationDeviceValue) (the first list as it is if it is not conform)
        """
        if HomeAutomationDevice.check_values_conformity(values):
            givenKeys = [value.homeAutomationDeviceValueKey for value in values]
            values = values + [value for value in basicValues if value.homeAutomationDeviceValueKey not in givenKeys]

        return values

    @staticmethod
    def get_value_class(valueClassName: str):
        """
            method used for get a class of value from its name: HomeAutomationDeviceValue, or one of its daughters
            (a daughter written by a mod is found as soon as the mod is loaded)

                return:
                    class (None if the name is unknown)
        """
        valueClass = None
        classesToSearch = [HomeAutomationDeviceValue]

        while classesToSearch != [] and valueClass is None:
            currentClass = classesToSearch.pop(0)

            if currentClass.__name__ == valueClassName:
                valueClass = currentClass
            else:
                # __subclasses__: gives the direct daughters of a class, their own daughters are searched after
                classesToSearch = classesToSearch + currentClass.__subclasses__()

        return valueClass

    @staticmethod
    def get_value_classes_names(value: HomeAutomationDeviceValue):
        """
            method used for get the name of the class of a value, then the names of its mothers until HomeAutomationDeviceValue
            (they are saved with the value: if the class of a mod is not found, the value is loaded with the first known mother)

                return:
                    list(str)
        """
        classesNames = []

        # __mro__: the class, then its mother, then the mother of its mother...
        for currentClass in type(value).__mro__:
            if issubclass(currentClass, HomeAutomationDeviceValue):
                classesNames.append(currentClass.__name__)

        return classesNames

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event
            (HomeAutomationDeviceDiffChecked replaces their values. Written again by a daughter or a mod which has other private informations)

                return:
                    list(str)
        """
        return ["homeAutomationDeviceAddress"]

    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (a datetime can be unknown: its text is then empty, restore_informations reads it and builds again the values)

                return:
                    list(str)
        """
        return ["homeAutomationDeviceLastSeenDatetime", "homeAutomationDeviceValues", "homeAutomationDeviceProtocolDevice"]

    @staticmethod
    def get_protocol_device_class(protocolDeviceClassName: str):
        """
            method used for get a class of ProtocolDevice from its name: ProtocolDevice, or one of its daughters
            (a daughter written by a mod is found as soon as the mod is loaded)

                return:
                    class (None if the name is unknown)
        """
        protocolDeviceClass = None
        classesToSearch = [ProtocolDevice]

        while classesToSearch != [] and protocolDeviceClass is None:
            currentClass = classesToSearch.pop(0)

            if currentClass.__name__ == protocolDeviceClassName:
                protocolDeviceClass = currentClass
            else:
                # __subclasses__: gives the direct daughters of a class, their own daughters are searched after
                classesToSearch = classesToSearch + currentClass.__subclasses__()

        return protocolDeviceClass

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

    @property
    def homeAutomationDeviceValues(self):
        # locked device: copies of the values are given, their modification has no effect on the device
        if self.readOnly:
            return copy.deepcopy(self._homeAutomationDeviceValues)

        # copy of the list only: the values are the ones of the device, they can be modified
        return self._homeAutomationDeviceValues.copy()

    @homeAutomationDeviceValues.setter
    def homeAutomationDeviceValues(self, value):
        if self.readOnly == False:
            if self.check_values_conformity(value):
                self._homeAutomationDeviceValues = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceValues must be list of conform HomeAutomationDeviceValue with different keys")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceProtocolDevice(self):
        # locked device: a copy is given, its modification has no effect on the device
        if self.readOnly:
            return copy.deepcopy(self._homeAutomationDeviceProtocolDevice)

        return self._homeAutomationDeviceProtocolDevice

    @homeAutomationDeviceProtocolDevice.setter
    def homeAutomationDeviceProtocolDevice(self, value):
        if self.readOnly == False:
            if self.check_protocol_device_conformity(value):
                self.link_protocol_device(value)
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceProtocolDevice must be None or a conform ProtocolDevice of the protocol of the device")
        else:
            raise PermissionError("readOnly class")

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

    def check_homeAutomationDeviceValues_conformity(self):
        """
            method used for check the homeAutomationDeviceValues attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceValuesIsConform = False

        if self.check_values_conformity(self._homeAutomationDeviceValues):
            homeAutomationDeviceValuesIsConform = True

        return homeAutomationDeviceValuesIsConform

    def check_homeAutomationDeviceProtocolDevice_conformity(self):
        """
            method used for check the homeAutomationDeviceProtocolDevice attribute conformity

                return:
                    bool
        """
        return self.check_protocol_device_conformity(self._homeAutomationDeviceProtocolDevice)

    def check_protocol_device_conformity(self, protocolDevice):
        """
            method used for check if a ProtocolDevice can describe this device: same protocol, and an address that the protocol accepts
            (a device whose protocol or address is not known yet accepts all of them)

                return:
                    bool (True for None: nothing is known)
        """
        isConform = False

        if protocolDevice is None:
            isConform = True

        elif self.check_attribute_type_conformity(protocolDevice, ProtocolDevice) and protocolDevice.check_conformity():
            if self._homeAutomationDeviceProtocolName in ["", protocolDevice.protocolDeviceProtocolName]:
                if self._homeAutomationDeviceAddress == "" or protocolDevice.check_device_address_conformity(self._homeAutomationDeviceAddress):
                    isConform = True

        return isConform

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
                    and self.check_homeAutomationDeviceLastSeenDatetime_conformity()
                    and self.check_homeAutomationDeviceValues_conformity()
                    and self.check_homeAutomationDeviceProtocolDevice_conformity()):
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

    def get_control_right(self):
        """
            method used for get the right that a user needs for give an order to the device, chosen by its role
            (written again by the devices whose class is enough: a lock always needs the right to open the doors)

                return:
                    str (see USER_RIGHTS in globalValues)
        """
        return HOME_AUTOMATION_ROLES_RIGHTS.get(self.homeAutomationDeviceRole, USER_RIGHT_CONTROL_DEVICES)

    def get_state_events(self, key: str, oldContent, newContent):
        """
            method used by HomeAutomationDeviceManager when a content changes, for know which other events describe the change (light turned on, motion detected...)

                return:
                    list(str) (keys of get_event_classes of HomeAutomationDeviceManager, [] for only have the event of the value)
        """
        return []

    def is_momentary_value(self, key: str):
        """
            method used by HomeAutomationDeviceManager for know if a value is an action and not a state, a button pressed for example
            (two identical actions are two events: the same button pressed twice)

                return:
                    bool
        """
        return False

    """have methods"""
    def have_value(self, key: str):
        """
            method used for check if the device has a value

                return:
                    bool
        """
        haveValue = False

        if self.get_value(key) is not None:
            haveValue = True

        return haveValue

    """get methods"""
    def get_value(self, key: str):
        """
            method used for get a value from its key
            (the value is the one of the device and can be modified, except if the device is locked: it is then a copy)

                example:
                    device.get_value("brightness")

                return:
                    HomeAutomationDeviceValue (None if the device does not have it)
        """
        foundValue = None

        for value in self.homeAutomationDeviceValues:
            if value.homeAutomationDeviceValueKey == key:
                foundValue = value
                break

        return foundValue

    def get_writable_values(self):
        """
            method used for get the values that the user can change, for example for show them on a page of settings

                return:
                    list(HomeAutomationDeviceValue) ([] if there is none)
        """
        foundValues = []

        for value in self.homeAutomationDeviceValues:
            if value.homeAutomationDeviceValueIsWritable:
                foundValues.append(value)

        return foundValues

    def get_attributes_values(self, places: list = None):
        """
            method used for get the attributes that the user can change, written like values: the same page can show both
            (the key of each value is the name of the attribute, for update_device of HomeAutomationDeviceManager)
            (written again by the daughters, and by the mods, for add their own attributes)
                - places: places proposed for the device (list(Place)), None for not propose to move it

                example:
                    device.get_attributes_values(domicile.domicilePlaces)

                return:
                    list(HomeAutomationDeviceValue) (they are not in the values of the device)
        """
        attributes = [self.create_text_attribute("homeAutomationDeviceName")]

        if places is not None:
            choices = [{"value": "", "name": "unknown"}]

            for place in places:
                if HomeAutomationDeviceValue.check_name_conformity(place.placeName):
                    choices.append({"value": place.placeId, "name": place.placeName})

            attributes.append(HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueKey="homeAutomationDevicePlaceId", homeAutomationDeviceValueChoices=choices, homeAutomationDeviceValueConfirmed=self.homeAutomationDevicePlaceId, homeAutomationDeviceValueIsWritable=True, readOnly=False))

        attributes.append(self.create_choice_attribute("homeAutomationDeviceRole", HOME_AUTOMATION_ROLES))
        attributes.append(self.create_text_attribute("homeAutomationDeviceManufacturer"))
        attributes.append(self.create_text_attribute("homeAutomationDeviceModel"))
        attributes.append(HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="isActive", homeAutomationDeviceValueConfirmed=self.isActive, homeAutomationDeviceValueIsWritable=True, readOnly=False))

        return attributes

    def create_text_attribute(self, attributeName: str):
        """
            method used by get_attributes_values for describe an attribute which is a short text

                return:
                    HomeAutomationDeviceTextValue
        """
        return HomeAutomationDeviceTextValue(homeAutomationDeviceValueKey=attributeName, homeAutomationDeviceTextValueMaximumLength=MAX_HOME_AUTOMATION_NAME_LENGTH, homeAutomationDeviceValueConfirmed=getattr(self, attributeName), homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def create_number_attribute(self, attributeName: str, unit: str = ""):
        """
            method used by get_attributes_values for describe an attribute which is a positive number

                return:
                    HomeAutomationDeviceNumberValue
        """
        return HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey=attributeName, homeAutomationDeviceNumberValueUnit=unit, homeAutomationDeviceNumberValueMinimum=0, homeAutomationDeviceValueConfirmed=getattr(self, attributeName), homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def create_choice_attribute(self, attributeName: str, proposedTexts: list):
        """
            method used by get_attributes_values for describe an attribute chosen in a list
            (the text of the device is added if it is not in the list: a mod can use its own ones)

                return:
                    HomeAutomationDeviceChoiceValue
        """
        content = getattr(self, attributeName)
        choices = [{"value": "", "name": "unknown"}] + [{"value": text, "name": text} for text in proposedTexts]

        if content != "" and content not in proposedTexts:
            choices.append({"value": content, "name": content})

        return HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueKey=attributeName, homeAutomationDeviceValueChoices=choices, homeAutomationDeviceValueConfirmed=content, homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def get_waiting_values(self):
        """
            method used for get the values asked and not yet confirmed by the device: the protocol reads them for know what to send

                return:
                    list(HomeAutomationDeviceValue) ([] if there is none)
        """
        foundValues = []

        for value in self.homeAutomationDeviceValues:
            if value.is_waiting():
                foundValues.append(value)

        return foundValues

    def get_values_contents(self):
        """
            method used for get the contents of all the values, for example for write them in a log or in an event: the secret ones are hidden

                example:
                    {"brightness": {"confirmed": 20, "requested": 50}, "code": {"confirmed": "hidden", "requested": "hidden"}}

                return:
                    dict (the keys are the keys of the values)
        """
        contents = {}

        for value in self._homeAutomationDeviceValues:
            if value.homeAutomationDeviceValueIsSecret:
                contents[value.homeAutomationDeviceValueKey] = {"confirmed": "hidden", "requested": "hidden"}
            else:
                contents[value.homeAutomationDeviceValueKey] = {"confirmed": value.homeAutomationDeviceValueConfirmed, "requested": value.homeAutomationDeviceValueRequested}

        return contents

    """add methods"""
    def add_value(self, value: HomeAutomationDeviceValue):
        """
            method used for add a value at the end of the values

                return:
                    bool (False if the class is locked, if the value is not conform or has no key, or if its key is already used)
        """
        valueAdded = False

        if self.readOnly == False:
            if self.check_values_conformity(self._homeAutomationDeviceValues + [value]):
                self._homeAutomationDeviceValues = self._homeAutomationDeviceValues + [value]
                self.update_update_informations()
                valueAdded = True

        return valueAdded

    """remove methods"""
    def remove_value(self, key: str):
        """
            method used for remove a value from its key

                return:
                    bool (False if the class is locked or if the device does not have the value)
        """
        valueRemoved = False

        if self.readOnly == False:
            value = self.get_value(key)

            if value is not None:
                self._homeAutomationDeviceValues = [keptValue for keptValue in self._homeAutomationDeviceValues if keptValue is not value]
                self.update_update_informations()
                valueRemoved = True

        return valueRemoved

    """request methods"""
    def request_value(self, key: str, content):
        """
            method used for ask a new content for a value of the device: it is waiting until the device confirms it
            (the class does not send anything: the protocol of the device reads the waiting values)

                example:
                    device.request_value("brightness", 50)

                return:
                    bool (False if the device or the value is locked, if the device does not have the value or if it does not accept the content)
        """
        success = False

        if self.readOnly == False:
            value = self.get_value(key)

            if value is not None:
                if value.request_value(content):
                    self.update_update_informations()
                    success = True

        return success

    def cancel_request(self, key: str):
        """
            method used for forget the content asked for a value of the device

                return:
                    bool (False if the device or the value is locked, if the device does not have the value or if nothing is asked)
        """
        success = False

        if self.readOnly == False:
            value = self.get_value(key)

            if value is not None:
                if value.cancel_request():
                    self.update_update_informations()
                    success = True

        return success

    def confirm_value(self, key: str, content):
        """
            method used for note the content of a value given by the device

                return:
                    bool (False if the device or the value is locked, if the device does not have the value or if the content does not have the awaited type)
        """
        success = False

        if self.readOnly == False:
            value = self.get_value(key)

            if value is not None:
                if value.confirm_value(content):
                    self.update_update_informations()
                    success = True

        return success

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

    """protocol methods"""
    def link_protocol_device(self, protocolDevice: ProtocolDevice):
        """
            method used for write the ProtocolDevice of the device: a device without protocol takes its protocol

                return:
                    None
        """
        self._homeAutomationDeviceProtocolDevice = protocolDevice
        self._unknownProtocolDeviceRecord = {}

        if protocolDevice is not None and self._homeAutomationDeviceProtocolName == "":
            self._homeAutomationDeviceProtocolName = protocolDevice.protocolDeviceProtocolName

    def get_protocol_device_record(self, excludeChecksum: bool = False):
        """
            method used by to_dict for get the ProtocolDevice and the names of its classes

                return:
                    dict (None if there is no ProtocolDevice)
        """
        record = None
        protocolDevice = self._homeAutomationDeviceProtocolDevice

        if protocolDevice is not None:
            classesNames = [currentClass.__name__ for currentClass in type(protocolDevice).__mro__ if issubclass(currentClass, ProtocolDevice)]
            protocolDeviceData = protocolDevice.to_dict(excludeChecksum)

            # class of a mod loaded with a mother of its class: nothing of the mod is lost
            if classesNames[0] in self._unknownProtocolDeviceRecord.get("protocolDeviceClassesNames", []):
                classesNames = self._unknownProtocolDeviceRecord["protocolDeviceClassesNames"].copy()
                protocolDeviceData = {**self._unknownProtocolDeviceRecord["protocolDeviceData"], **protocolDeviceData}

            record = {
                "protocolDeviceClassesNames": classesNames,
                "protocolDeviceData": protocolDeviceData
            }

        return record

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the saved datetime and the saved values of the device, called by __init_from_dict__ after the creation of the class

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

        self.restore_values(data["homeAutomationDeviceValues"])

        return self.restore_protocol_device(data["homeAutomationDeviceProtocolDevice"])

    def restore_protocol_device(self, record: dict):
        """
            method used for build again the ProtocolDevice from its record, with the first of its classes which is known, an exception is raised if a data is bad
            (the class of a mod which is disabled, or which fails, is replaced by its mother: a mod must not prevent the device from being loaded)

                return:
                    bool
        """
        protocolDevice = None
        classesNames = []

        if record is not None:
            classesNames = record["protocolDeviceClassesNames"]

            if self.check_attribute_type_conformity(classesNames, list) == False:
                raise TypeError("protocolDeviceClassesNames must be list of str")

            for className in classesNames:
                protocolDeviceClass = self.get_protocol_device_class(className)

                if protocolDeviceClass is not None:
                    try:
                        protocolDevice = protocolDeviceClass.__init_from_dict__(record["protocolDeviceData"])
                    except Exception as error:
                        # a class of the core refuses only bad data: its mother must not hide the problem
                        if protocolDeviceClass in CORE_PROTOCOL_DEVICES_CLASSES:
                            raise error

                if protocolDevice is not None:
                    break

            if protocolDevice is None:
                raise ValueError("class of the ProtocolDevice is unknown")

        if self.check_protocol_device_conformity(protocolDevice) == False:
            raise TypeError("homeAutomationDeviceProtocolDevice must be None or a conform ProtocolDevice of the protocol of the device")

        self.link_protocol_device(protocolDevice)

        if protocolDevice is not None and type(protocolDevice).__name__ != classesNames[0]:
            self._unknownProtocolDeviceRecord = copy.deepcopy(record)

        return True

    def restore_values(self, valuesData: list):
        """
            method used for build again the values from their data (given by to_dict), an exception is raised if a data is bad

                return:
                    bool
        """
        values = []
        unknownValuesClasses = {}

        if self.check_attribute_type_conformity(valuesData, list) == False:
            raise TypeError("homeAutomationDeviceValues must be list")

        for valueData in valuesData:
            classesNames = valueData["valueClassesNames"]

            if self.check_attribute_type_conformity(classesNames, list) == False or all(self.check_attribute_type_conformity(name, str) for name in classesNames) == False:
                raise TypeError("valueClassesNames must be list of str")

            value = self.restore_value(classesNames, valueData["valueData"])
            values.append(value)

            if type(value).__name__ != classesNames[0]:
                unknownValuesClasses[value.uuid] = classesNames.copy()

        if self.check_values_conformity(values) == False:
            raise TypeError("homeAutomationDeviceValues must be list of conform HomeAutomationDeviceValue with different keys")

        self._homeAutomationDeviceValues = values
        self._unknownValuesClasses = unknownValuesClasses

        return True

    def restore_value(self, valueClassesNames: list, valueData: dict):
        """
            method used for build again one value, with the first of its classes which is known
            (the class of a mod which is disabled, or which fails, is replaced by its mother: a mod must not prevent the device from being loaded)

                return:
                    HomeAutomationDeviceValue (an exception is raised if a data of the value is bad, or if no class is known)
        """
        value = None

        for valueClassName in valueClassesNames:
            valueClass = self.get_value_class(valueClassName)

            if valueClass is not None:
                try:
                    value = valueClass.__init_from_dict__(valueData)
                except Exception as error:
                    # a class of the core refuses only bad data: its mother must not hide the problem
                    if valueClass in CORE_VALUES_CLASSES:
                        raise error

            if value is not None:
                break

        if value is None:
            raise ValueError("class of the value is unknown")

        return value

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

                    elif key == "homeAutomationDeviceValues":
                        self.homeAutomationDeviceValues = updateData[key]
                        success = True

                    else:
                        pass

                # after the other ones: it must agree with the new protocol and the new address
                if "homeAutomationDeviceProtocolDevice" in updateData:
                    self.homeAutomationDeviceProtocolDevice = updateData["homeAutomationDeviceProtocolDevice"]
                    success = True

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
        homeAutomationDeviceValues = []

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                for value in self._homeAutomationDeviceValues:
                    classesNames = self.get_value_classes_names(value)

                    # value of a mod loaded with a mother of its class: the names of its real classes are kept
                    if value.uuid in self._unknownValuesClasses and classesNames[0] in self._unknownValuesClasses[value.uuid]:
                        classesNames = self._unknownValuesClasses[value.uuid].copy()

                    homeAutomationDeviceValues.append({
                        'valueClassesNames': classesNames,
                        'valueData': value.to_dict(excludeChecksum)
                    })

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
                    'homeAutomationDeviceLastSeenDatetimeIsoFormat': self.homeAutomationDeviceLastSeenDatetimeIsoFormat,
                    'homeAutomationDeviceValues': homeAutomationDeviceValues,
                    'homeAutomationDeviceProtocolDevice': self.get_protocol_device_record(excludeChecksum)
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
            (the address is not written, only the keys of the values are written)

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
                homeAutomationDeviceLastSeenDatetimeIsoFormat: {self.homeAutomationDeviceLastSeenDatetimeIsoFormat}\n\
                homeAutomationDeviceValues: {[value.homeAutomationDeviceValueKey for value in self._homeAutomationDeviceValues]}\n\
                homeAutomationDeviceProtocolDevice: {type(self._homeAutomationDeviceProtocolDevice).__name__}\n")
        else:
            return NOT_CONFORM_TEXT
