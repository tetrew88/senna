"""core imports"""
from globalValues import BUTTON_GESTURES_CHOICES
from globalValues import HOME_AUTOMATION_VALUE_BUTTON
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import Sensor
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceChoiceValue import HomeAutomationDeviceChoiceValue

"""basic values"""
BASIC_DESCRIPTION = "instance of button controller"
BASIC_CLASS_DESCRIPTION = "class which describes a button which gives orders to the house, it controls nothing by itself: wall button, doorbell..."

class ButtonController(Sensor):
    """
        class which describes a button which gives orders to the house, it controls nothing by itself: wall button, doorbell...
            (a gesture is an action and not a state: two identical presses give two events HomeAutomationDeviceButtonPressed)

            example:
                button = ButtonController(homeAutomationDeviceName="bedside button", readOnly=False)
                button.confirm_value("button1", BUTTON_LONG_PRESS)
                button.get_last_gesture()               -> "longPress"

            heritage:
                MainClass
                HomeAutomationDevice
                Sensor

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
                    get_button_key: method used for get the key of the value of a button (return: str (example: "button1", the first button is the number 1))
                    create_button_value: method used for create the value of a button, it contains its last gesture (return: HomeAutomationDeviceChoiceValue)
                    create_basic_values: method used for create the values that all the devices of the class have (return: list(HomeAutomationDeviceValue))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ButtonController)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ButtonController)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ButtonController)

                state methods:
                    is_momentary_value: method used by HomeAutomationDeviceManager for know if a value is an action and not a state: it is for the buttons (return: bool)
                    get_state_events: method used by HomeAutomationDeviceManager for know if a button was pressed (return: list(str) (["buttonPressed"], or the events of the mother))

                buttons methods:
                    get_buttons_keys: method used for get the keys of the values of the buttons (return: list(str) (example: ["button1", "button2"]))
                    get_last_gesture: method used for get the last gesture on a button (return: str (see BUTTON_GESTURES in globalValues, None if the button is unknown or was never pressed))
    """

    def __init__(self, homeAutomationDeviceName: str = "", homeAutomationDeviceRole: str = "", homeAutomationDeviceDomicileId: str = "", homeAutomationDevicePlaceId: str = "", homeAutomationDeviceProtocolName: str = "", homeAutomationDeviceAddress: str = "", homeAutomationDeviceEngineName: str = "", homeAutomationDeviceManufacturer: str = "", homeAutomationDeviceModel: str = "", homeAutomationDeviceIsReachable: bool = False, homeAutomationDeviceLastSeenDatetime: datetime = None, homeAutomationDeviceValues: list = None, homeAutomationDeviceProtocolDevice: ProtocolDevice = None, id: int = 0, readOnly: bool = True, classType: str = "ButtonController", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ButtonController", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Sensor.__init__(self,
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
    def get_button_key(buttonNumber: int):
        """
            method used for get the key of the value of a button

                return:
                    str (example: "button1", the first button is the number 1)
        """
        return f"{HOME_AUTOMATION_VALUE_BUTTON}{buttonNumber}"

    @staticmethod
    def create_button_value(buttonNumber: int):
        """
            method used for create the value of a button, it contains its last gesture

                return:
                    HomeAutomationDeviceChoiceValue
        """
        # copy: the list of globalValues is shared by all the buttons
        return HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueKey=ButtonController.get_button_key(buttonNumber), homeAutomationDeviceValueName=f"button {buttonNumber}", homeAutomationDeviceValueChoices=copy.deepcopy(BUTTON_GESTURES_CHOICES), readOnly=False)

    @staticmethod
    def create_basic_values():
        """
            method used for create the values that all the devices of the class have

                return:
                    list(HomeAutomationDeviceValue)
        """
        return Sensor.create_basic_values() + [ButtonController.create_button_value(1)]

    ###methods###
    """state methods"""
    def is_momentary_value(self, key: str):
        """
            method used by HomeAutomationDeviceManager for know if a value is an action and not a state: it is for the buttons

                return:
                    bool
        """
        return key in self.get_buttons_keys() or Sensor.is_momentary_value(self, key)

    def get_state_events(self, key: str, oldContent, newContent):
        """
            method used by HomeAutomationDeviceManager for know if a button was pressed

                return:
                    list(str) (["buttonPressed"], or the events of the mother)
        """
        stateEvents = Sensor.get_state_events(self, key, oldContent, newContent)

        if key in self.get_buttons_keys():
            stateEvents = stateEvents + ["buttonPressed"]

        return stateEvents

    """buttons methods"""
    def get_buttons_keys(self):
        """
            method used for get the keys of the values of the buttons

                return:
                    list(str) (example: ["button1", "button2"])
        """
        buttonsKeys = []

        for value in self._homeAutomationDeviceValues:
            key = value.homeAutomationDeviceValueKey

            # button1, button2..., but not buttonColor
            if key.startswith(HOME_AUTOMATION_VALUE_BUTTON) and key[len(HOME_AUTOMATION_VALUE_BUTTON):].isdecimal():
                buttonsKeys.append(key)

        return buttonsKeys

    def get_last_gesture(self, buttonNumber: int = 1):
        """
            method used for get the last gesture on a button

                return:
                    str (see BUTTON_GESTURES in globalValues, None if the button is unknown or was never pressed)
        """
        gesture = None
        value = self.get_value(self.get_button_key(buttonNumber))

        if value is not None:
            gesture = value.homeAutomationDeviceValueConfirmed

        return gesture
