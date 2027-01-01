"""core imports"""
from globalValues import USER_RIGHT_OPEN_DOORS
from globalValues import COVER_CLOSING
from globalValues import COVER_MOVEMENTS_CHOICES
from globalValues import COVER_OPENING
from globalValues import COVER_ROLES
from globalValues import COVER_STOPPED
from globalValues import COVER_TYPES
from globalValues import HOME_AUTOMATION_ROLE_SHUTTER
from globalValues import HOME_AUTOMATION_VALUE_MOVEMENT
from globalValues import HOME_AUTOMATION_VALUE_POSITION
from globalValues import MAX_COVER_POSITION
from globalValues import MIN_COVER_POSITION
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceChoiceValue import HomeAutomationDeviceChoiceValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue

"""basic values"""
BASIC_DESCRIPTION = "instance of cover controller"
BASIC_CLASS_DESCRIPTION = "class which describes a cover: shutter, blind, curtain, awning, garage door, gate..."

class CoverController(ControllableDevice):
    """
        class which describes a cover: shutter, blind, curtain, awning, garage door, gate...
            (position: 0 % is closed, 100 % is open, the protocol converts it)
            (a cover which does not know its position: remove its value with remove_value(HOME_AUTOMATION_VALUE_POSITION), it is then opened and closed by its movement)
            (a garage door and a gate do not have the role of a shutter: an order given to all the shutters never opens them)

            example:
                shutter = CoverController(homeAutomationDeviceName="bedroom shutter", coverType=COVER_SHUTTER, readOnly=False)
                shutter.open_cover()                    -> asked by the user
                shutter.stop_cover()                    -> the order to open is forgotten
                shutter.set_position(50)                -> half open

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

                coverType: str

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

                cover controller informations:
                    coverType: kind of cover, see COVER_TYPES in globalValues (any other text is accepted), "" if it is unknown (str)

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
                    get_usual_role: method used for get the role of a kind of cover: a garage door and a gate are not shutters (return: str (see HOME_AUTOMATION_ROLES in globalValues))
                    create_basic_values: method used for create the values that all the devices of the class have (return: list(HomeAutomationDeviceValue))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: CoverController)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: CoverController)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: CoverController)

                right methods:
                    get_control_right: method used for get the right that a user needs for give an order to the device: a garage door and a gate open the domicile, whatever their role (return: str (see USER_RIGHTS in globalValues))

                check methods:
                    check_coverType_conformity: method used for check the coverType attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                state methods:
                    has_position: method used for know if the cover knows its position (return: bool)
                    get_position: method used for get the last position given by the cover, in % (0: closed, 100: open) (return: int or float (None if it is unknown))
                    is_open: method used for know if the cover is open, even a little (return: bool (False if the position is unknown))
                    is_closed: method used for know if the cover is completely closed (return: bool (False if the position is unknown))
                    is_moving: method used for know if the cover is opening or closing now (return: bool (False if it is unknown))
                    get_state_events: method used by HomeAutomationDeviceManager for know if the cover was opened or closed (return: list(str) (["deviceOpened"], ["deviceClosed"], or the events of the mother))

                order methods:
                    request_value: method used for ask a new content for a value of the cover: a position and a movement replace each other, a stopped cover must not start again for its old position (return: bool (False if the device or the value is locked, if the device does not have the value or if it does not accept the content))
                    open_cover: method used for ask to the cover to open completely (return: bool (False if the device is locked, or if it does not have the value))
                    close_cover: method used for ask to the cover to close completely (return: bool (False if the device is locked, or if it does not have the value))
                    stop_cover: method used for ask to the cover to stop where it is (return: bool (False if the device is locked, or if it does not have the value))
                    set_position: method used for ask a position to the cover, in % (0: closed, 100: open) (return: bool (False if the cover is locked, if it does not know its position or if the number is not conform))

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

    def __init__(self, coverType: str = "", homeAutomationDeviceName: str = "", homeAutomationDeviceRole: str = None, homeAutomationDeviceDomicileId: str = "", homeAutomationDevicePlaceId: str = "", homeAutomationDeviceProtocolName: str = "", homeAutomationDeviceAddress: str = "", homeAutomationDeviceEngineName: str = "", homeAutomationDeviceManufacturer: str = "", homeAutomationDeviceModel: str = "", homeAutomationDeviceIsReachable: bool = False, homeAutomationDeviceLastSeenDatetime: datetime = None, homeAutomationDeviceValues: list = None, homeAutomationDeviceProtocolDevice: ProtocolDevice = None, id: int = 0, readOnly: bool = True, classType: str = "CoverController", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "CoverController", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # None: role not given, "" is a choice of the user
            if homeAutomationDeviceRole is None:
                homeAutomationDeviceRole = self.get_usual_role(coverType)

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

            if coverType == "" or self.check_name_conformity(coverType):
                self._coverType = coverType
            else:
                raise TypeError("coverType must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_usual_role(coverType: str):
        """
            method used for get the role of a kind of cover: a garage door and a gate are not shutters

                return:
                    str (see HOME_AUTOMATION_ROLES in globalValues)
        """
        usualRole = HOME_AUTOMATION_ROLE_SHUTTER

        if HomeAutomationDevice.check_attribute_type_conformity(coverType, str):
            usualRole = COVER_ROLES.get(coverType, HOME_AUTOMATION_ROLE_SHUTTER)

        return usualRole

    @staticmethod
    def create_basic_values():
        """
            method used for create the values that all the devices of the class have

                return:
                    list(HomeAutomationDeviceValue)
        """
        return ControllableDevice.create_basic_values() + [
            HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey=HOME_AUTOMATION_VALUE_POSITION, homeAutomationDeviceNumberValueUnit="%", homeAutomationDeviceNumberValueMinimum=MIN_COVER_POSITION, homeAutomationDeviceNumberValueMaximum=MAX_COVER_POSITION, homeAutomationDeviceValueIsWritable=True, readOnly=False),
            HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueKey=HOME_AUTOMATION_VALUE_MOVEMENT, homeAutomationDeviceValueChoices=COVER_MOVEMENTS_CHOICES, homeAutomationDeviceValueIsWritable=True, readOnly=False)
        ]

    ###Properties###
    @property
    def coverType(self):
        return self._coverType

    @coverType.setter
    def coverType(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                # the role follows the type, except if the user chose another one
                if self.homeAutomationDeviceRole == self.get_usual_role(self._coverType):
                    self._homeAutomationDeviceRole = self.get_usual_role(value)

                self._coverType = value
                self.update_update_informations()
            else:
                raise TypeError("coverType must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """right methods"""
    def get_control_right(self):
        """
            method used for get the right that a user needs for give an order to the device: a garage door and a gate open the domicile, whatever their role

                return:
                    str (see USER_RIGHTS in globalValues)
        """
        right = HomeAutomationDevice.get_control_right(self)

        if self.coverType in COVER_ROLES:
            right = USER_RIGHT_OPEN_DOORS

        return right

    """check methods"""
    def check_coverType_conformity(self):
        """
            method used for check the coverType attribute conformity

                return:
                    bool
        """
        coverTypeIsConform = False

        if self.coverType == "" or self.check_name_conformity(self.coverType):
            coverTypeIsConform = True

        return coverTypeIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ControllableDevice.check_attributes_conformity(self):
            if self.check_coverType_conformity():
                attributesAreConform = True

        return attributesAreConform

    """state methods"""
    def has_position(self):
        """
            method used for know if the cover knows its position

                return:
                    bool
        """
        return self.have_value(HOME_AUTOMATION_VALUE_POSITION)

    def get_position(self):
        """
            method used for get the last position given by the cover, in % (0: closed, 100: open)

                return:
                    int or float (None if it is unknown)
        """
        content = None
        value = self.get_value(HOME_AUTOMATION_VALUE_POSITION)

        if value is not None:
            content = value.homeAutomationDeviceValueConfirmed

        return content

    def is_open(self):
        """
            method used for know if the cover is open, even a little

                return:
                    bool (False if the position is unknown)
        """
        position = self.get_position()

        return position is not None and position > MIN_COVER_POSITION

    def is_closed(self):
        """
            method used for know if the cover is completely closed

                return:
                    bool (False if the position is unknown)
        """
        position = self.get_position()

        return position is not None and position <= MIN_COVER_POSITION

    def is_moving(self):
        """
            method used for know if the cover is opening or closing now

                return:
                    bool (False if it is unknown)
        """
        value = self.get_value(HOME_AUTOMATION_VALUE_MOVEMENT)

        return value is not None and value.homeAutomationDeviceValueConfirmed in (COVER_OPENING, COVER_CLOSING)

    def get_state_events(self, key: str, oldContent, newContent):
        """
            method used by HomeAutomationDeviceManager for know if the cover was opened or closed

                return:
                    list(str) (["deviceOpened"], ["deviceClosed"], or the events of the mother)
        """
        stateEvents = ControllableDevice.get_state_events(self, key, oldContent, newContent)

        if key == HOME_AUTOMATION_VALUE_POSITION:
            wasOpen = oldContent is not None and oldContent > MIN_COVER_POSITION
            isOpen = newContent > MIN_COVER_POSITION

            # from 30 % to 60 %: the cover was already open
            if isOpen and wasOpen == False:
                stateEvents = stateEvents + ["deviceOpened"]
            elif isOpen == False and wasOpen:
                stateEvents = stateEvents + ["deviceClosed"]

        return stateEvents

    """order methods"""
    def request_value(self, key: str, content):
        """
            method used for ask a new content for a value of the cover: a position and a movement replace each other, a stopped cover must not start again for its old position

                return:
                    bool (False if the device or the value is locked, if the device does not have the value or if it does not accept the content)
        """
        success = ControllableDevice.request_value(self, key, content)

        if success:
            if key == HOME_AUTOMATION_VALUE_POSITION:
                self.cancel_request(HOME_AUTOMATION_VALUE_MOVEMENT)
            elif key == HOME_AUTOMATION_VALUE_MOVEMENT:
                self.cancel_request(HOME_AUTOMATION_VALUE_POSITION)

        return success

    def open_cover(self):
        """
            method used for ask to the cover to open completely

                return:
                    bool (False if the device is locked, or if it does not have the value)
        """
        if self.has_position():
            success = self.request_value(HOME_AUTOMATION_VALUE_POSITION, MAX_COVER_POSITION)
        else:
            success = self.request_value(HOME_AUTOMATION_VALUE_MOVEMENT, COVER_OPENING)

        return success

    def close_cover(self):
        """
            method used for ask to the cover to close completely

                return:
                    bool (False if the device is locked, or if it does not have the value)
        """
        if self.has_position():
            success = self.request_value(HOME_AUTOMATION_VALUE_POSITION, MIN_COVER_POSITION)
        else:
            success = self.request_value(HOME_AUTOMATION_VALUE_MOVEMENT, COVER_CLOSING)

        return success

    def stop_cover(self):
        """
            method used for ask to the cover to stop where it is

                return:
                    bool (False if the device is locked, or if it does not have the value)
        """
        return self.request_value(HOME_AUTOMATION_VALUE_MOVEMENT, COVER_STOPPED)

    def set_position(self, position: float):
        """
            method used for ask a position to the cover, in % (0: closed, 100: open)

                return:
                    bool (False if the cover is locked, if it does not know its position or if the number is not conform)
        """
        return self.request_value(HOME_AUTOMATION_VALUE_POSITION, position)

    """attributes methods"""
    def get_attributes_values(self, places: list = None):
        """
            method used for get the attributes that the user can change, written like values
            (places: places proposed for the device, None for not propose to move it)

                return:
                    list(HomeAutomationDeviceValue)
        """
        return ControllableDevice.get_attributes_values(self, places) + [self.create_choice_attribute("coverType", COVER_TYPES)]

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
                    if key == "coverType":
                        self.coverType = updateData[key]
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
                    'coverType': self.coverType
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
                    self.coverType = data['coverType']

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
                coverType: {self.coverType}\n")
        else:
            return NOT_CONFORM_TEXT
