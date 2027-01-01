"""core imports"""
from globalValues import HOME_AUTOMATION_VALUE_VALVE_OPEN
from globalValues import VALVE_TYPES
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import HomeAutomationDeviceBooleanValue

"""basic values"""
BASIC_DESCRIPTION = "instance of valve controller"
BASIC_CLASS_DESCRIPTION = "class which describes a valve: it opens and closes the arrival of the water, of the gas..."

class ValveController(ControllableDevice):
    """
        class which describes a valve: it opens and closes the arrival of the water, of the gas...
            (it has no role by default: an order given to all the waterings of the domicile must not open the valve of the gas, the user chooses its role)

            example:
                valve = ValveController(homeAutomationDeviceName="main water", valveType=VALVE_WATER, readOnly=False)
                valve.close_valve()                     -> asked by the user, or by a scenario after a leak
                valve.confirm_value("valveOpen", False) -> the valve has answered
                valve.is_open()                         -> False

            heritage:
                MainClass
                HomeAutomationDevice
                ControllableDevice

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

                valveType: str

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

                valve controller informations:
                    valveType: what goes through the valve, see VALVE_TYPES in globalValues (any other text is accepted), "" if it is unknown (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ValveController)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ValveController)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ValveController)

                check methods:
                    check_valveType_conformity: method used for check the valveType attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                state methods:
                    is_open: method used for know if the valve is open, it is the last state given by the valve (return: bool (False if the state is unknown))
                    get_state_events: method used by HomeAutomationDeviceManager for know if the valve was opened or closed (return: list(str) (["deviceOpened"], ["deviceClosed"], or the events of the mother))

                order methods:
                    open_valve: method used for ask to open the valve (return: bool (False if the device is locked, or if it does not have the value))
                    close_valve: method used for ask to close the valve (return: bool (False if the device is locked, or if it does not have the value))

                attributes methods:
                    get_attributes_values: method used for get the attributes that the user can change, written like values (return: list(HomeAutomationDeviceValue))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, valveType: str = "", homeAutomationDeviceName: str = "", homeAutomationDeviceRole: str = "", homeAutomationDeviceDomicileId: str = "", homeAutomationDevicePlaceId: str = "", homeAutomationDeviceProtocolName: str = "", homeAutomationDeviceAddress: str = "", homeAutomationDeviceEngineName: str = "", homeAutomationDeviceManufacturer: str = "", homeAutomationDeviceModel: str = "", homeAutomationDeviceIsReachable: bool = False, homeAutomationDeviceLastSeenDatetime: datetime = None, homeAutomationDeviceValues: list = None, homeAutomationDeviceProtocolDevice: ProtocolDevice = None, id: int = 0, readOnly: bool = True, classType: str = "ValveController", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ValveController", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ControllableDevice.__init__(self,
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

            if valveType == "" or self.check_name_conformity(valveType):
                self._valveType = valveType
            else:
                raise TypeError("valveType must be a short text without invisible character")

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
        return ControllableDevice.create_basic_values() + [
            HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey=HOME_AUTOMATION_VALUE_VALVE_OPEN, homeAutomationDeviceValueIsWritable=True, readOnly=False)
        ]

    ###Properties###
    @property
    def valveType(self):
        return self._valveType

    @valveType.setter
    def valveType(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._valveType = value
                self.update_update_informations()
            else:
                raise TypeError("valveType must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_valveType_conformity(self):
        """
            method used for check the valveType attribute conformity

                return:
                    bool
        """
        valveTypeIsConform = False

        if self.valveType == "" or self.check_name_conformity(self.valveType):
            valveTypeIsConform = True

        return valveTypeIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ControllableDevice.check_attributes_conformity(self):
            if self.check_valveType_conformity():
                attributesAreConform = True

        return attributesAreConform

    """state methods"""
    def is_open(self):
        """
            method used for know if the valve is open, it is the last state given by the valve

                return:
                    bool (False if the state is unknown)
        """
        value = self.get_value(HOME_AUTOMATION_VALUE_VALVE_OPEN)

        return value is not None and value.homeAutomationDeviceValueConfirmed == True

    def get_state_events(self, key: str, oldContent, newContent):
        """
            method used by HomeAutomationDeviceManager for know if the valve was opened or closed

                return:
                    list(str) (["deviceOpened"], ["deviceClosed"], or the events of the mother)
        """
        stateEvents = ControllableDevice.get_state_events(self, key, oldContent, newContent)

        if key == HOME_AUTOMATION_VALUE_VALVE_OPEN:
            if newContent == True:
                stateEvents = stateEvents + ["deviceOpened"]

            # None: first state received, nothing changed
            elif oldContent is not None:
                stateEvents = stateEvents + ["deviceClosed"]

        return stateEvents

    """order methods"""
    def open_valve(self):
        """
            method used for ask to open the valve

                return:
                    bool (False if the device is locked, or if it does not have the value)
        """
        return self.request_value(HOME_AUTOMATION_VALUE_VALVE_OPEN, True)

    def close_valve(self):
        """
            method used for ask to close the valve

                return:
                    bool (False if the device is locked, or if it does not have the value)
        """
        return self.request_value(HOME_AUTOMATION_VALUE_VALVE_OPEN, False)

    """attributes methods"""
    def get_attributes_values(self, places: list = None):
        """
            method used for get the attributes that the user can change, written like values
            (places: places proposed for the device, None for not propose to move it)

                return:
                    list(HomeAutomationDeviceValue)
        """
        return ControllableDevice.get_attributes_values(self, places) + [self.create_choice_attribute("valveType", VALVE_TYPES)]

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
                    if key == "valveType":
                        self.valveType = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ControllableDevice.update(self, updateData):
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
            superData = ControllableDevice.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'valveType': self.valveType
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
                    self.valveType = data['valveType']

                    if ControllableDevice.from_dict(self, data):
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
            return (f"{ControllableDevice.__str__(self)}\
                valveType: {self.valveType}\n")
        else:
            return NOT_CONFORM_TEXT
