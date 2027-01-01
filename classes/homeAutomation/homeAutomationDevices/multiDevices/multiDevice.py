"""core imports"""
from globalValues import USER_RIGHT_CONTROL_ALARM
from globalValues import USER_RIGHT_OPEN_DOORS
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *

"""basic values"""
BASIC_DESCRIPTION = "instance of multi device"
BASIC_CLASS_DESCRIPTION = "class which describes a device which does several things: each thing is a part, and each part is a normal device (relay, light, sensor...)"

class MultiDevice(HomeAutomationDevice):
    """
        class which describes a device which does several things: each thing is a part, and each part is a normal device (relay, light, sensor...)
            (a double relay has two parts Relay, a plug which measures its consumption has a Switch and a MeasureSensor)
            (each part has its own name, its own role and its own place: a double relay can control two rooms)
            (there is only one real device: the parts follow its protocol, its program, its domicile and its reachability, see align_parts)
            (the address of a part is only its number inside the device, for example the endpoint of a Z-Wave device)

            example:
                kitchenRelay = Relay(homeAutomationDeviceName="light of the kitchen", homeAutomationDeviceAddress="1", readOnly=False)
                hallRelay = Relay(homeAutomationDeviceName="light of the hall", homeAutomationDeviceAddress="2", readOnly=False)
                doubleRelay = MultiDevice(multiDeviceParts=[kitchenRelay, hallRelay], homeAutomationDeviceName="double relay", readOnly=False)

                doubleRelay.get_part(hallRelay.uuid).turn_on()
                doubleRelay.get_parts_by_class(Relay)   -> [kitchenRelay, hallRelay]

            heritage:
                MainClass
                HomeAutomationDevice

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

                multiDeviceParts: list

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

                multi device informations:
                    multiDeviceParts: parts of the device, each one is a normal device: relay, light, sensor... (saved with the names of their classes) (list)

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
                    get_part_classes: method used for get the classes accepted for the parts, written again by the daughters (return: tuple (of classes))
                    check_parts_conformity: method used for check if a value is a list of conform devices, all different, whose classes are accepted (return: bool)
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event: the parts contain their address (return: list(str))
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ when the class is built again: restore_informations builds the parts (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MultiDevice)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MultiDevice)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MultiDevice)

                right methods:
                    get_control_right: method used for get the right that a user needs for give an order to the device: the one of its most sensitive part if it has a door or an alarm (return: str (see USER_RIGHTS in globalValues))

                check methods:
                    check_multiDeviceParts_conformity: method used for check the multiDeviceParts attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    align_parts: method used for give to the parts the informations of the whole device: there is only one real device (return: None)
                    have_part: method used for check if the device has a part (return: bool)
                    get_part: method used for get a part from its uuid (return: HomeAutomationDevice (None if the part is unknown))
                    get_parts_by_class: method used for get the parts of a class, the ones of its daughters too (return: list(HomeAutomationDevice) ([] if there is none))
                    add_part: method used for add a part to the device (return: bool (False if the class is locked, or if the part is not accepted or already there))
                    remove_part: method used for remove a part of the device (return: bool (False if the class is locked or if the part is unknown))

                reachability methods:
                    set_reachable: method used for note that the device answers, now: all its parts answer too (return: bool (False if the class is locked))
                    set_unreachable: method used for note that the device does not answer anymore: its parts do not answer either (return: bool (False if the class is locked))

                restore methods:
                    restore_informations: method used for restore the informations of the device, then build again its parts (return: bool)
                    restore_parts: method used for build again the parts from their records (given by to_dict), an exception is raised if a record is bad (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict, each part is written with the names of its classes (return: dict ({} if the class is not conform, or if a part can not be written: nothing is lost by a bad save))

                base methods:
                    __str__: method used for get the text of the class, only the names of the parts are written (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, multiDeviceParts: list = None, homeAutomationDeviceName: str = "", homeAutomationDeviceRole: str = "", homeAutomationDeviceDomicileId: str = "", homeAutomationDevicePlaceId: str = "", homeAutomationDeviceProtocolName: str = "", homeAutomationDeviceAddress: str = "", homeAutomationDeviceEngineName: str = "", homeAutomationDeviceManufacturer: str = "", homeAutomationDeviceModel: str = "", homeAutomationDeviceIsReachable: bool = False, homeAutomationDeviceLastSeenDatetime: datetime = None, homeAutomationDeviceValues: list = None, homeAutomationDeviceProtocolDevice: ProtocolDevice = None, id: int = 0, readOnly: bool = True, classType: str = "MultiDevice", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MultiDevice", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            HomeAutomationDevice.__init__(self,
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

            if multiDeviceParts is None:
                multiDeviceParts = []

            if self.check_parts_conformity(multiDeviceParts):
                # copy: the list given can be changed later without effect on the device
                self._multiDeviceParts = multiDeviceParts.copy()

                # records of the parts when the device was loaded: they keep the informations of a disabled mod
                self._partsRecords = {}

                self.align_parts()
            else:
                raise TypeError("multiDeviceParts must be list of conform devices, all different")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_part_classes():
        """
            method used for get the classes accepted for the parts, written again by the daughters

                return:
                    tuple (of classes)
        """
        return (HomeAutomationDevice,)

    @classmethod
    def check_parts_conformity(cls, parts):
        """
            method used for check if a value is a list of conform devices, all different, whose classes are accepted
            (a part is a simple device: it can not be a MultiDevice, and only the whole device has a ProtocolDevice)

                return:
                    bool
        """
        partsAreConform = False
        partsUuids = []

        if cls.check_attribute_type_conformity(parts, list):
            partsAreConform = True

            # only one bad part is enough for refuse the list
            for part in parts:
                if (isinstance(part, cls.get_part_classes())
                        and isinstance(part, MultiDevice) == False
                        and part.homeAutomationDeviceProtocolDevice is None
                        and part.check_conformity()
                        and part.uuid not in partsUuids):
                    partsUuids.append(part.uuid)
                else:
                    partsAreConform = False
                    break

        return partsAreConform

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event: the parts contain their address

                return:
                    list(str)
        """
        return HomeAutomationDevice.get_hidden_attributes_names() + ["multiDeviceParts"]

    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ when the class is built again: restore_informations builds the parts

                return:
                    list(str)
        """
        return HomeAutomationDevice.get_restored_attributes_names() + ["multiDeviceParts"]

    ###Properties###
    @property
    def multiDeviceParts(self):
        # locked device: locked copies of the parts are given, an order to a copy would never be sent
        if self.readOnly:
            parts = copy.deepcopy(self._multiDeviceParts)

            for part in parts:
                part._readOnly = True

            return parts

        # copy of the list only: the parts are the ones of the device
        return self._multiDeviceParts.copy()

    @multiDeviceParts.setter
    def multiDeviceParts(self, value):
        if self.readOnly == False:
            if self.check_parts_conformity(value):
                self._multiDeviceParts = value.copy()
                self.align_parts()
                self.update_update_informations()
            else:
                raise TypeError("multiDeviceParts must be list of conform devices, all different")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """right methods"""
    def get_control_right(self):
        """
            method used for get the right that a user needs for give an order to the device
            (its own values can act on all its parts: if one of them opens a door or is a part of the alarm, this right is needed. Each part has its own right)

                return:
                    str (see USER_RIGHTS in globalValues)
        """
        right = HomeAutomationDevice.get_control_right(self)
        partsRights = [part.get_control_right() for part in self.multiDeviceParts]

        for sensitiveRight in [USER_RIGHT_CONTROL_ALARM, USER_RIGHT_OPEN_DOORS]:
            if sensitiveRight in partsRights:
                right = sensitiveRight

        return right

    """check methods"""
    def check_multiDeviceParts_conformity(self):
        """
            method used for check the multiDeviceParts attribute conformity

                return:
                    bool
        """
        return self.check_parts_conformity(self._multiDeviceParts)

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        return HomeAutomationDevice.check_attributes_conformity(self) and self.check_multiDeviceParts_conformity()

    """parts methods"""
    def align_parts(self):
        """
            method used for give to the parts the informations of the whole device: there is only one real device
            (called by the methods of the class. Call it after a direct change of one of these attributes: protocol, program, domicile, reachability)

                return:
                    None
        """
        for part in self._multiDeviceParts:
            # direct writing: it is not a modification of the part, a locked part follows the device too
            part._homeAutomationDeviceProtocolName = self._homeAutomationDeviceProtocolName
            part._homeAutomationDeviceEngineName = self._homeAutomationDeviceEngineName
            part._homeAutomationDeviceDomicileId = self._homeAutomationDeviceDomicileId
            part._homeAutomationDeviceIsReachable = self._homeAutomationDeviceIsReachable
            part._homeAutomationDeviceLastSeenDatetime = self._homeAutomationDeviceLastSeenDatetime

            # a part without place is in the place of the device
            if part._homeAutomationDevicePlaceId == "":
                part._homeAutomationDevicePlaceId = self._homeAutomationDevicePlaceId

    def have_part(self, partUuid: str):
        """
            method used for check if the device has a part

                return:
                    bool
        """
        return self.get_part(partUuid) is not None

    def get_part(self, partUuid: str):
        """
            method used for get a part from its uuid

                return:
                    HomeAutomationDevice (None if the part is unknown)
        """
        foundPart = None

        for part in self.multiDeviceParts:
            if part.uuid == partUuid:
                foundPart = part
                break

        return foundPart

    def get_parts_by_class(self, partClass: type):
        """
            method used for get the parts of a class, the ones of its daughters too

                example, all the lights of the device:
                    device.get_parts_by_class(LightController)

                return:
                    list(HomeAutomationDevice) ([] if there is none)
        """
        return [part for part in self.multiDeviceParts if isinstance(part, partClass)]

    def add_part(self, part: HomeAutomationDevice):
        """
            method used for add a part to the device

                return:
                    bool (False if the class is locked, or if the part is not accepted or already there)
        """
        success = False

        if self.readOnly == False:
            if self.check_parts_conformity(self._multiDeviceParts + [part]):
                self.multiDeviceParts = self._multiDeviceParts + [part]
                success = True

        return success

    def remove_part(self, partUuid: str):
        """
            method used for remove a part of the device

                return:
                    bool (False if the class is locked or if the part is unknown)
        """
        success = False

        if self.readOnly == False and self.have_part(partUuid):
            self.multiDeviceParts = [part for part in self._multiDeviceParts if part.uuid != partUuid]
            success = True

        return success

    """reachability methods"""
    def set_reachable(self):
        """
            method used for note that the device answers, now: all its parts answer too

                return:
                    bool (False if the class is locked)
        """
        success = HomeAutomationDevice.set_reachable(self)
        self.align_parts()

        return success

    def set_unreachable(self):
        """
            method used for note that the device does not answer anymore: its parts do not answer either

                return:
                    bool (False if the class is locked)
        """
        success = HomeAutomationDevice.set_unreachable(self)
        self.align_parts()

        return success

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the informations of the device, then build again its parts

                return:
                    bool
        """
        HomeAutomationDevice.restore_informations(self, data)

        return self.restore_parts(data["multiDeviceParts"])

    def restore_parts(self, partsData: list):
        """
            method used for build again the parts from their records (given by to_dict), an exception is raised if a record is bad
            (the class of a mod which is disabled is replaced by its mother, its informations are kept)

                return:
                    bool
        """
        # imported here: the tool imports all the classes of devices
        from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool

        if self.check_attribute_type_conformity(partsData, list) == False:
            raise TypeError("multiDeviceParts must be list")

        # None: damaged record, the list is then refused
        parts = [HomeAutomationDeviceTool.build_device(partData) for partData in partsData]

        if self.check_parts_conformity(parts) == False:
            raise TypeError("multiDeviceParts must be list of conform devices, all different")

        self._multiDeviceParts = parts
        self._partsRecords = {partData["uuid"]: partData for partData in partsData}
        self.align_parts()

        return True

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (when the device changes of place, the parts which were in the same place follow it)

                return:
                    bool
        """
        oldPlaceId = self._homeAutomationDevicePlaceId
        success = HomeAutomationDevice.update(self, updateData)

        if self.readOnly == False and self.check_attribute_type_conformity(updateData, dict):
            if "multiDeviceParts" in updateData:
                self.multiDeviceParts = updateData["multiDeviceParts"]
                success = True

            for part in self._multiDeviceParts:
                if part._homeAutomationDevicePlaceId == oldPlaceId:
                    part._homeAutomationDevicePlaceId = self._homeAutomationDevicePlaceId

            self.align_parts()

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict, each part is written with the names of its classes

                return:
                    dict ({} if the class is not conform, or if a part can not be written: nothing is lost by a bad save)
        """
        # imported here: the tool imports all the classes of devices
        from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool

        data = {}
        superData = HomeAutomationDevice.to_dict(self, excludeChecksum)

        if superData:
            partsData = [HomeAutomationDeviceTool.get_device_record(part, self._partsRecords.get(part.uuid), keepRequests=True) for part in self._multiDeviceParts]

            if {} not in partsData:
                data = {
                    'multiDeviceParts': partsData
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class, only the names of the parts are written

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{HomeAutomationDevice.__str__(self)}\
                multiDeviceParts: {[part.homeAutomationDeviceName for part in self._multiDeviceParts]}\n")
        else:
            return NOT_CONFORM_TEXT
