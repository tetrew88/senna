"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_SOCKET
from globalValues import HOME_AUTOMATION_VALUE_ENERGY
from globalValues import HOME_AUTOMATION_VALUE_POWER
from globalValues import MEASURE_SENSOR_ENERGY
from globalValues import MEASURE_SENSOR_POWER
from globalValues import MEASURE_SENSOR_UNITS
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.switch import Switch
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue

"""basic values"""
BASIC_DESCRIPTION = "instance of plug"
BASIC_CLASS_DESCRIPTION = "class which describes a plug: it turns on and turns off what is plugged in it, and it can measure its consumption"

class Plug(Switch):
    """
        class which describes a plug: it turns on and turns off what is plugged in it, and it can measure its consumption
            (a plug which measures nothing: remove its values with remove_value(HOME_AUTOMATION_VALUE_POWER) and remove_value(HOME_AUTOMATION_VALUE_ENERGY))
            (its consumption is added to the one of its place, see get_place_measures of HomeAutomationDeviceManager)

            example:
                plug = Plug(homeAutomationDeviceName="washing machine", readOnly=False)
                plug.turn_on()                          -> asked by the user
                plug.confirm_value("power", 850)        -> given by the plug
                plug.get_power()                        -> 850

            heritage:
                MainClass
                HomeAutomationDevice
                ControllableDevice
                OnOffControllableDevice
                Switch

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
                    create_basic_values: method used for create the values that all the devices of the class have (return: list(HomeAutomationDeviceValue))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Plug)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Plug)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Plug)

                consumption methods:
                    has_measure: method used for know if the plug measures its consumption (return: bool)
                    get_power: method used for get the power used now by what is plugged, in W (see the unit of the value) (return: int or float (None if it is unknown))
                    get_energy: method used for get the energy used since the plug counts it, in kWh (see the unit of the value) (return: int or float (None if it is unknown))
    """

    def __init__(self, homeAutomationDeviceName: str = "", homeAutomationDeviceRole: str = HOME_AUTOMATION_ROLE_SOCKET, homeAutomationDeviceDomicileId: str = "", homeAutomationDevicePlaceId: str = "", homeAutomationDeviceProtocolName: str = "", homeAutomationDeviceAddress: str = "", homeAutomationDeviceEngineName: str = "", homeAutomationDeviceManufacturer: str = "", homeAutomationDeviceModel: str = "", homeAutomationDeviceIsReachable: bool = False, homeAutomationDeviceLastSeenDatetime: datetime = None, homeAutomationDeviceValues: list = None, homeAutomationDeviceProtocolDevice: ProtocolDevice = None, id: int = 0, readOnly: bool = True, classType: str = "Plug", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Plug", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Switch.__init__(self,
                            homeAutomationDeviceName=homeAutomationDeviceName,
                            homeAutomationDeviceRole=homeAutomationDeviceRole,
                            homeAutomationDeviceDomicileId=homeAutomationDeviceDomicileId,
                            homeAutomationDevicePlaceId=homeAutomationDevicePlaceId,
                            homeAutomationDeviceProtocolName=homeAutomationDeviceProtocolName,
                            homeAutomationDeviceAddress=homeAutomationDeviceAddress,
                            homeAutomationDeviceEngineName=homeAutomationDeviceEngineName,
                            homeAutomationDeviceManufacturer=homeAutomationDeviceManufacturer,
                            homeAutomationDeviceModel=homeAutomationDeviceModel,
                            homeAutomationDeviceIsReachable=homeAutomationDeviceIsReachable,
                            homeAutomationDeviceLastSeenDatetime=homeAutomationDeviceLastSeenDatetime,
                            homeAutomationDeviceValues=homeAutomationDeviceValues,
                            homeAutomationDeviceProtocolDevice=homeAutomationDeviceProtocolDevice,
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

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def create_basic_values():
        """
            method used for create the values that all the devices of the class have

                return:
                    list(HomeAutomationDeviceValue)
        """
        return Switch.create_basic_values() + [
            HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey=HOME_AUTOMATION_VALUE_POWER, homeAutomationDeviceNumberValueUnit=MEASURE_SENSOR_UNITS[MEASURE_SENSOR_POWER], readOnly=False),
            HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey=HOME_AUTOMATION_VALUE_ENERGY, homeAutomationDeviceNumberValueUnit=MEASURE_SENSOR_UNITS[MEASURE_SENSOR_ENERGY], readOnly=False)
        ]

    ###methods###
    """consumption methods"""
    def has_measure(self):
        """
            method used for know if the plug measures its consumption

                return:
                    bool
        """
        return self.have_value(HOME_AUTOMATION_VALUE_POWER) or self.have_value(HOME_AUTOMATION_VALUE_ENERGY)

    def get_power(self):
        """
            method used for get the power used now by what is plugged, in W (see the unit of the value)

                return:
                    int or float (None if it is unknown)
        """
        content = None
        value = self.get_value(HOME_AUTOMATION_VALUE_POWER)

        if value is not None:
            content = value.homeAutomationDeviceValueConfirmed

        return content

    def get_energy(self):
        """
            method used for get the energy used since the plug counts it, in kWh (see the unit of the value)

                return:
                    int or float (None if it is unknown)
        """
        content = None
        value = self.get_value(HOME_AUTOMATION_VALUE_ENERGY)

        if value is not None:
            content = value.homeAutomationDeviceValueConfirmed

        return content
