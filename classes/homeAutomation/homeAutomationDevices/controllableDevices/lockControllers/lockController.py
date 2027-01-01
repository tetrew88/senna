"""core imports"""
from globalValues import USER_RIGHT_OPEN_DOORS
from globalValues import HOME_AUTOMATION_ROLE_LOCKING
from globalValues import HOME_AUTOMATION_VALUE_DOOR_LOCKED
from globalValues import HOME_AUTOMATION_VALUE_JAMMED
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import HomeAutomationDeviceBooleanValue

"""basic values"""
BASIC_DESCRIPTION = "instance of lock controller"
BASIC_CLASS_DESCRIPTION = "class which describes the lock of a door: it is locked, unlocked, and it can say that it is jammed"

class LockController(ControllableDevice):
    """
        class which describes the lock of a door: it is locked, unlocked, and it can say that it is jammed
            (lock and unlock, written in MainClass, protect the class against the modifications: for the door, use lock_door and unlock_door)
            (it has its own role, locking: an order given to the lights or to the relays of a place never unlocks a door)
            (the codes of the keyboard of a lock are not managed: a mod which adds them must use a secret value)

            example:
                lock = LockController(homeAutomationDeviceName="front door", readOnly=False)
                lock.lock_door()                        -> asked by the user
                lock.confirm_value("doorLocked", True)  -> the lock has answered
                lock.is_door_locked()                   -> True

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: LockController)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: LockController)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: LockController)

                right methods:
                    get_control_right: method used for get the right that a user needs for give an order to the device: a lock always opens a door, whatever its role (return: str (see USER_RIGHTS in globalValues))

                state methods:
                    is_door_locked: method used for know if the door is locked, it is the last state given by the lock (return: bool (False if the state is unknown))
                    is_jammed: method used for know if the lock could not finish its movement: the door is perhaps not locked (return: bool (False if it is unknown))
                    get_state_events: method used by HomeAutomationDeviceManager for know if the door was locked or unlocked, or if the lock is jammed (return: list(str) (["doorLocked"], ["doorUnlocked"], ["lockJammed"], or the events of the mother))

                order methods:
                    lock_door: method used for ask to lock the door (return: bool (False if the device is locked, or if it does not have the value))
                    unlock_door: method used for ask to unlock the door (return: bool (False if the device is locked, or if it does not have the value))
    """

    def __init__(self, homeAutomationDeviceName: str = "", homeAutomationDeviceRole: str = HOME_AUTOMATION_ROLE_LOCKING, homeAutomationDeviceDomicileId: str = "", homeAutomationDevicePlaceId: str = "", homeAutomationDeviceProtocolName: str = "", homeAutomationDeviceAddress: str = "", homeAutomationDeviceEngineName: str = "", homeAutomationDeviceManufacturer: str = "", homeAutomationDeviceModel: str = "", homeAutomationDeviceIsReachable: bool = False, homeAutomationDeviceLastSeenDatetime: datetime = None, homeAutomationDeviceValues: list = None, homeAutomationDeviceProtocolDevice: ProtocolDevice = None, id: int = 0, readOnly: bool = True, classType: str = "LockController", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "LockController", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
            HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey=HOME_AUTOMATION_VALUE_DOOR_LOCKED, homeAutomationDeviceValueIsWritable=True, readOnly=False),
            HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey=HOME_AUTOMATION_VALUE_JAMMED, readOnly=False)
        ]

    ###methods###
    """right methods"""
    def get_control_right(self):
        """
            method used for get the right that a user needs for give an order to the device: a lock always opens a door, whatever its role

                return:
                    str (see USER_RIGHTS in globalValues)
        """
        return USER_RIGHT_OPEN_DOORS

    """state methods"""
    def is_door_locked(self):
        """
            method used for know if the door is locked, it is the last state given by the lock

                return:
                    bool (False if the state is unknown)
        """
        value = self.get_value(HOME_AUTOMATION_VALUE_DOOR_LOCKED)

        return value is not None and value.homeAutomationDeviceValueConfirmed == True

    def is_jammed(self):
        """
            method used for know if the lock could not finish its movement: the door is perhaps not locked

                return:
                    bool (False if it is unknown)
        """
        value = self.get_value(HOME_AUTOMATION_VALUE_JAMMED)

        return value is not None and value.homeAutomationDeviceValueConfirmed == True

    def get_state_events(self, key: str, oldContent, newContent):
        """
            method used by HomeAutomationDeviceManager for know if the door was locked or unlocked, or if the lock is jammed

                return:
                    list(str) (["doorLocked"], ["doorUnlocked"], ["lockJammed"], or the events of the mother)
        """
        stateEvents = ControllableDevice.get_state_events(self, key, oldContent, newContent)

        if key == HOME_AUTOMATION_VALUE_DOOR_LOCKED:
            if newContent == True:
                stateEvents = stateEvents + ["doorLocked"]

            # None: first state received, the door was already unlocked
            elif oldContent is not None:
                stateEvents = stateEvents + ["doorUnlocked"]
        elif key == HOME_AUTOMATION_VALUE_JAMMED and newContent == True:
            stateEvents = stateEvents + ["lockJammed"]

        return stateEvents

    """order methods"""
    def lock_door(self):
        """
            method used for ask to lock the door

                return:
                    bool (False if the device is locked, or if it does not have the value)
        """
        return self.request_value(HOME_AUTOMATION_VALUE_DOOR_LOCKED, True)

    def unlock_door(self):
        """
            method used for ask to unlock the door

                return:
                    bool (False if the device is locked, or if it does not have the value)
        """
        return self.request_value(HOME_AUTOMATION_VALUE_DOOR_LOCKED, False)
