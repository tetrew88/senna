"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightController import LightController

"""basic values"""
BASIC_DESCRIPTION = "instance of led strip"
BASIC_CLASS_DESCRIPTION = "class which describes a led strip"

class LedStrip(LightController):
    """
        class which describes a led strip

            example:
                strip = LedStrip(homeAutomationDeviceName="kitchen worktop", ledStripLength=2.5, ledStripLedCount=150, readOnly=False)
                strip.turn_on()

            heritage:
                MainClass
                HomeAutomationDevice
                ControllableDevice
                OnOffControllableDevice
                LightController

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

                ledStripLength: float
                ledStripLedCount: int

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

                led strip informations:
                    ledStripLength: length of the strip in meters, 0 if it is unknown (float)
                    ledStripLedCount: number of leds of the strip, 0 if it is unknown (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: LedStrip)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: LedStrip)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: LedStrip)

                check methods:
                    check_ledStripLength_conformity: method used for check the ledStripLength attribute conformity (return: bool)
                    check_ledStripLedCount_conformity: method used for check the ledStripLedCount attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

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

    def __init__(self, ledStripLength: float = 0.0, ledStripLedCount: int = 0, homeAutomationDeviceName: str = "", homeAutomationDeviceRole: str = HOME_AUTOMATION_ROLE_LIGHTING, homeAutomationDeviceDomicileId: str = "", homeAutomationDevicePlaceId: str = "", homeAutomationDeviceProtocolName: str = "", homeAutomationDeviceAddress: str = "", homeAutomationDeviceEngineName: str = "", homeAutomationDeviceManufacturer: str = "", homeAutomationDeviceModel: str = "", homeAutomationDeviceIsReachable: bool = False, homeAutomationDeviceLastSeenDatetime: datetime = None, homeAutomationDeviceValues: list = None, homeAutomationDeviceProtocolDevice: ProtocolDevice = None, id: int = 0, readOnly: bool = True, classType: str = "LedStrip", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "LedStrip", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            LightController.__init__(self,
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

            if self.check_positive_number_conformity(ledStripLength):
                if self.check_attribute_type_conformity(ledStripLedCount, int) and self.check_positive_number_conformity(ledStripLedCount):
                    self._ledStripLength = float(ledStripLength)
                    self._ledStripLedCount = ledStripLedCount
                else:
                    raise TypeError("ledStripLedCount must be a positive integer")
            else:
                raise TypeError("ledStripLength must be a positive number")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def ledStripLength(self):
        return self._ledStripLength

    @ledStripLength.setter
    def ledStripLength(self, value):
        if self.readOnly == False:
            if self.check_positive_number_conformity(value):
                self._ledStripLength = float(value)
                self.update_update_informations()
            else:
                raise TypeError("ledStripLength must be a positive number")
        else:
            raise PermissionError("readOnly class")

    @property
    def ledStripLedCount(self):
        return self._ledStripLedCount

    @ledStripLedCount.setter
    def ledStripLedCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int) and self.check_positive_number_conformity(value):
                self._ledStripLedCount = value
                self.update_update_informations()
            else:
                raise TypeError("ledStripLedCount must be a positive integer")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_ledStripLength_conformity(self):
        """
            method used for check the ledStripLength attribute conformity

                return:
                    bool
        """
        ledStripLengthIsConform = False

        if self.check_positive_number_conformity(self.ledStripLength):
            ledStripLengthIsConform = True

        return ledStripLengthIsConform

    def check_ledStripLedCount_conformity(self):
        """
            method used for check the ledStripLedCount attribute conformity

                return:
                    bool
        """
        ledStripLedCountIsConform = False

        if self.check_attribute_type_conformity(self.ledStripLedCount, int) and self.check_positive_number_conformity(self.ledStripLedCount):
            ledStripLedCountIsConform = True

        return ledStripLedCountIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if LightController.check_attributes_conformity(self):
            if self.check_ledStripLength_conformity() and self.check_ledStripLedCount_conformity():
                attributesAreConform = True

        return attributesAreConform

    """attributes methods"""
    def get_attributes_values(self, places: list = None):
        """
            method used for get the attributes that the user can change, written like values
            (places: places proposed for the device, None for not propose to move it)

                return:
                    list(HomeAutomationDeviceValue)
        """
        return LightController.get_attributes_values(self, places) + [self.create_number_attribute("ledStripLength", "m"), self.create_number_attribute("ledStripLedCount")]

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
                    if key == "ledStripLength":
                        self.ledStripLength = updateData[key]
                        success = True

                    elif key == "ledStripLedCount":
                        self.ledStripLedCount = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if LightController.update(self, updateData):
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
            superData = LightController.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'ledStripLength': self.ledStripLength,
                    'ledStripLedCount': self.ledStripLedCount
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
                    self.ledStripLength = data['ledStripLength']
                    self.ledStripLedCount = data['ledStripLedCount']

                    if LightController.from_dict(self, data):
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
            return (f"{LightController.__str__(self)}\
                ledStripLength: {self.ledStripLength}\n\
                ledStripLedCount: {self.ledStripLedCount}\n")
        else:
            return NOT_CONFORM_TEXT
