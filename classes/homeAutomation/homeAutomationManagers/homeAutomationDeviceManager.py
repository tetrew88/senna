"""core imports"""
from globalValues import HOME_AUTOMATION_VALUE_WANTED_TEMPERATURE
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from classes.homeAutomation.homeAutomationManagers.homeAutomationManager import *
from classes.homeAutomation.protocolDevices.protocolDevice import ProtocolDevice
from classes.storages.elementStorage import ElementStorage
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool
from classes.tools.homeAutomationTools.placeTool import PlaceTool

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device manager"
BASIC_CLASS_DESCRIPTION = "class which manages the devices of the domicile: list, storage, contents asked and confirmed"

class HomeAutomationDeviceManager(HomeAutomationManager):
    """
        class which manages the devices of the domicile: list, storage, contents asked and confirmed

            it never speaks to a device:
                a program asks a content with request_value, the protocol of the device receives the event HomeAutomationDeviceValueRequested (or reads get_waiting_devices) and sends it
                when the device answers, its protocol calls confirm_value, set_device_reachable or set_device_unreachable

            each change of the list or of the informations of a device is saved immediately
            the contents given by the devices change often: they are saved by save_device and save_devices, and with each other change
            the contents asked are never saved: an old order must not open a door after a restart

            the parts of a MultiDevice are used like the other devices, with their own uuid: request_value, confirm_value, update_device...
            (there is only one real device: if a part gives a sign, the whole device answers, and it is always saved entirely)

            only one manager uses a storage of devices: another program must ask this one

            example:
                storage = EncryptedElementStorage(storageName="homeAutomationDevices", storagePath=EncryptedElementStorage.get_storage_path("homeAutomationDevices", "devices.sen"))
                storage.open()

                manager = HomeAutomationDeviceManager(managerName="devices", logFilePath="logs/devices.log", readOnly=False)
                manager.open(storage)

                manager.add_device(lamp)
                manager.request_value(lamp.uuid, "brightness", 50)      -> asked by the user
                manager.confirm_value(lamp.uuid, "brightness", 50)      -> called by the protocol, the lamp has answered

            security:
                the address of a device and the contents of the secret values are never in the log, in an event or in an error
                they are in the storage: it must be encrypted

            heritage:
                MainClass
                HomeAutomationManager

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

                managerName: str
                logFilePath: str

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

                manager informations:
                    managerName: name of the manager, written in its log (str)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    managerIsOpen: allow to know if the manager received its storage, see open (bool) (readonly)

                devices informations:
                    devicesCount: number of devices of the manager (int) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceManager)

                opening methods:
                    open: method used for choose where the devices are kept, then read them (return: bool (False if the class is locked or if the storage is not ready))
                    load_devices: method used for read the devices of the storage, the ones of the manager are replaced (return: bool (False if the devices can not be read: the ones of the manager do not change))

                get methods:
                    get_device: method used for get a device: it is the instance used by the manager, it shows the new values as soon as they are known (return: HomeAutomationDevice (None if the device is unknown))
                    get_control_right: method used for get the right that a user needs for give an order to a device or to a part (return: str ("" if the device is unknown: nobody has this right))
                    get_multi_device: method used for get the device which contains a part (return: MultiDevice (None if no device has this part))
                    get_devices: method used for get all the devices, in the order of the alphabet (return: list(HomeAutomationDevice))
                    get_devices_and_parts: method used for get all the devices and all the parts of the MultiDevice, in the order of the alphabet (return: list(HomeAutomationDevice))
                    find_devices: method used for get the devices which have the awaited values, in the order of the alphabet (return: list(HomeAutomationDevice) ([] if there is none, or if the filters are not conform))
                    get_waiting_devices: method used by a protocol for get the devices which have something to receive, see get_waiting_values of the device (return: list(HomeAutomationDevice))

                places methods:
                    get_place_measures: method used for get what the sensors of a place measure now: temperature, humidity... (return: dict (see PlaceTool.get_place_measures))
                    get_place_measure: method used for get one measure of a place (return: int or float (None if it is unknown))
                    get_place_detections: method used for get what the sensors of a place detect now: motion, open window... (return: dict (see PlaceTool.get_place_detections))
                    get_place_detection: method used for know if something is detected in a place (return: bool (None if it is unknown))
                    get_place_wanted_temperature: method used for get the temperature wanted in a place, in °C: the one of its thermostats (return: int or float (None if it is unknown))
                    set_place_wanted_temperature: method used for ask a temperature to all the thermostats of a place, in °C (return: bool (False if the place has no thermostat, or if at least one of them refuses))

                devices methods:
                    add_device: method used for add a device and save it: the manager uses this instance (return: bool (False if the device is locked or not conform, if it is already known, or if it can not be saved))
                    remove_device: method used for remove a device, from the storage too (return: bool (False if the device is unknown, or if the storage can not be written))
                    update_device: method used for change the informations of a device and save them, the device does not change if a value is bad (return: bool (False if the device is unknown, if a value is bad, or if the device can not be saved))
                    save_device: method used for save a device with its last confirmed values (return: bool)
                    save_devices: method used for save all the devices with their last confirmed values, for example before the end of the program (return: bool (False if at least one device is not saved))

                parts methods:
                    add_part: method used for add a part to a MultiDevice and save it (return: bool (False if the device is unknown or is not a MultiDevice, or if the part is not accepted or already known))
                    remove_part: method used for remove a part of a MultiDevice and save the device (return: bool (False if the device or the part is unknown, or if the device can not be saved))

                protocol methods:
                    set_protocol_device: method used by the protocol for give to a device what it knows about it, and save it (return: bool (False if the device is unknown or is a part, or if the ProtocolDevice is not the one of its protocol))
                    update_protocol_device: method used by the protocol for change its informations about a device and save them (return: bool (False if the device is unknown or has no ProtocolDevice, if a value is bad, or if the device can not be saved))

                values methods:
                    add_device_value: method used for give a new value to a device and save it, for example when the protocol discovers what the device can do (return: bool (False if the device is unknown, if the value is not conform or if its key is already used))
                    remove_device_value: method used for remove a value of a device and save the device (return: bool (False if the device is unknown, or if it does not have the value))
                    request_value: method used for ask a new content for a value of a device: on_event receives HomeAutomationDeviceValueRequested, and the protocol sends it (return: bool (False if the device or the value is unknown, if the device does not answer or if it does not accept the content))
                    cancel_request: method used for forget the content asked for a value of a device (return: bool (False if the device or the value is unknown, or if nothing is asked))
                    confirm_value: method used by the protocol for note the content given by a device: the device answers, it is reachable too (return: bool (False if the device or the value is unknown, or if the content does not have the awaited type))

                reachability methods:
                    set_device_reachable: method used by the protocol for note that a device gives a sign, now (return: bool (False if the device is unknown or locked))
                    set_device_unreachable: method used by the protocol for note that a device does not answer anymore (return: bool (False if the device is unknown or locked))

                search methods:
                    search_device: method used by the methods which change a device: a device not found is an event (return: HomeAutomationDevice (None if the manager is locked or if the device is unknown))
                    search_value: method used by the methods which change a value: a device or a value not found is an event (return: tuple (HomeAutomationDevice, HomeAutomationDeviceValue) (None in place of the one which is not found))
                    is_device_active: method used for know if a device can receive orders: a part is disabled too if its device is disabled (return: bool)
                    is_uuid_used: method used for know if a device, or one of its parts, is already in the manager (return: bool)
                    is_address_used: method used for know if another device of the manager is the same real device (return: bool)

                backup methods:
                    get_backups: method used before a change for keep the informations of a device and of its parts (return: list(tuple (HomeAutomationDevice, dict)))
                    restore_backups: method used after a refused change for give back to a device and to its parts their informations (return: None)

                storage methods:
                    save_record: method used for write a device in the storage, without event (return: bool)

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the device and the key of the value (return: str)
                    set_event_multi_device: method used for write in the extraData of an event about a part the uuid and the name of its device (return: None)
                    emit_device_event: method used for create an event about a device and emit it: it is written in the log and given to on_event (return: bool (False if on_event failed))
                    emit_protocol_event: method used for create an event about the ProtocolDevice of a device and emit it (return: bool (False if on_event failed))
                    emit_value_event: method used for create an event about a value of a device and emit it: it contains the old content and the new one, except if the value is secret (return: bool (False if on_event failed))
                    emit_state_events: method used for create the events which describe the change of a content: light turned on, motion detected... (return: bool (False if an event can not be created, or if on_event failed))
                    emit_device_updated: method used by update_device for create the event of the changed informations, with their old and new values in its extraData (return: bool (False if on_event failed))

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            HomeAutomationManager.__init__(self,
                                           managerName=managerName,
                                           logFilePath=logFilePath,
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

            # devices of the manager: {uuid of the device: HomeAutomationDevice}. They are saved by the storage, never with the manager
            self._devices = {}

            # last record of each device: the informations of a disabled mod stay in it, see get_device_record of HomeAutomationDeviceTool
            self._deviceRecords = {}

        except Exception as error:
            raise error

    ###Properties###
    @property
    def devicesCount(self):
        return len(self._devices)

    @devicesCount.setter
    def devicesCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """opening methods"""
    def open(self, storage: ElementStorage):
        """
            method used for choose where the devices are kept, then read them

                return:
                    bool (False if the class is locked or if the storage is not ready)
        """
        success = False

        with self._managerLock:
            if HomeAutomationManager.open(self, storage):
                success = self.load_devices()

        return success

    def load_devices(self):
        """
            method used for read the devices of the storage, the ones of the manager are replaced
                - a damaged device is signaled and not loaded, it stays in the storage
                - the devices are not reachable and nothing is asked to them: an old order must not open a door after a restart

                return:
                    bool (False if the devices can not be read: the ones of the manager do not change)
        """
        success = False

        with self._managerLock:
            if self.readOnly == False and self.managerIsOpen:
                records = self._elementStorage.read_elements()

                if records is not None:
                    success = True
                    self._devices = {}
                    self._deviceRecords = {}

                    for record in records:
                        device = HomeAutomationDeviceTool.build_device(record)

                        if device is not None:
                            self._devices[device.uuid] = device
                            self._deviceRecords[device.uuid] = record
                        else:
                            self.emit_device_event("failedLoad", None, "damaged record")
                else:
                    self.emit_device_event("failedLoad", None, "storage not read")

        return success

    """get methods"""
    def get_device(self, deviceUuid: str):
        """
            method used for get a device, or a part of a MultiDevice: it is the instance used by the manager, it shows the new values as soon as they are known
            (use the methods of the manager for change it: they create the events and save it)

                return:
                    HomeAutomationDevice (None if the device is unknown)
        """
        device = None

        if self.check_attribute_type_conformity(deviceUuid, str):
            device = self._devices.get(deviceUuid)

            if device is None:
                multiDevice = self.get_multi_device(deviceUuid)

                if multiDevice is not None:
                    device = multiDevice.get_part(deviceUuid)

        return device

    def get_control_right(self, deviceUuid: str):
        """
            method used for get the right that a user needs for give an order to a device or to a part
            (the manager does not know the users: the program checks the right, see execute of UserRightManager)

                example:
                    rights.execute(session, [manager.get_control_right(lamp.uuid)], manager.request_value, lamp.uuid, "on", True)

                return:
                    str ("" if the device is unknown: nobody has this right)
        """
        right = ""
        device = self.get_device(deviceUuid)

        if device is not None:
            right = device.get_control_right()

        return right

    def get_multi_device(self, partUuid: str):
        """
            method used for get the device which contains a part

                return:
                    MultiDevice (None if no device has this part)
        """
        multiDevice = None

        # copy: another thread can add a device at the same time
        for device in list(self._devices.copy().values()):
            if isinstance(device, MultiDevice) and device.have_part(partUuid):
                multiDevice = device
                break

        return multiDevice

    def get_devices(self):
        """
            method used for get all the devices, in the order of the alphabet: a MultiDevice is only one device, see get_devices_and_parts

                return:
                    list(HomeAutomationDevice)
        """
        # copy: another thread can add a device at the same time
        return HomeAutomationDeviceTool.sort_devices(list(self._devices.copy().values()))

    def get_devices_and_parts(self):
        """
            method used for get all the devices and all the parts of the MultiDevice, in the order of the alphabet

                return:
                    list(HomeAutomationDevice)
        """
        devices = []

        for device in self.get_devices():
            devices = devices + [device] + HomeAutomationDeviceTool.get_device_parts(device)

        return HomeAutomationDeviceTool.sort_devices(devices)

    def find_devices(self, filters: dict):
        """
            method used for get the devices and the parts which have the awaited values, in the order of the alphabet

                example, the lights of the kitchen:
                    manager.find_devices({"homeAutomationDeviceRole": HOME_AUTOMATION_ROLE_LIGHTING, "homeAutomationDevicePlaceId": kitchen.placeId})

                return:
                    list(HomeAutomationDevice) ([] if there is none, or if the filters are not conform)
        """
        return HomeAutomationDeviceTool.find_devices(self.get_devices_and_parts(), filters)

    def get_waiting_devices(self, protocolName: str = ""):
        """
            method used by a protocol for get the devices and the parts which have something to receive, see get_waiting_values of the device
            (protocolName: "" for all the protocols)

                return:
                    list(HomeAutomationDevice)
        """
        waitingDevices = [device for device in self.get_devices_and_parts() if device.get_waiting_values() != []]

        if protocolName != "":
            waitingDevices = HomeAutomationDeviceTool.find_devices(waitingDevices, {"homeAutomationDeviceProtocolName": protocolName})

        return waitingDevices

    """places methods"""
    def get_place_measures(self, placeId: str):
        """
            method used for get what the sensors of a place measure now: temperature, humidity...

                return:
                    dict ({type: {"value": int or float (None: unknown), "unit": str, "sensorsCount": int, "answeringSensorsCount": int}})
        """
        return PlaceTool.get_place_measures(placeId, self.get_devices())

    def get_place_measure(self, placeId: str, measureType: str):
        """
            method used for get one measure of a place

                example, the temperature of the kitchen:
                    manager.get_place_measure(kitchen.placeId, MEASURE_SENSOR_TEMPERATURE)

                return:
                    int or float (None if it is unknown)
        """
        return PlaceTool.get_place_measure(placeId, self.get_devices(), measureType)

    def get_place_detections(self, placeId: str):
        """
            method used for get what the sensors of a place detect now: motion, open window...

                return:
                    dict ({type: {"isDetected": bool (None: unknown), "sensorsCount": int, "answeringSensorsCount": int}})
        """
        return PlaceTool.get_place_detections(placeId, self.get_devices())

    def get_place_detection(self, placeId: str, detectionType: str):
        """
            method used for know if something is detected in a place

                return:
                    bool (None if it is unknown)
        """
        return PlaceTool.get_place_detection(placeId, self.get_devices(), detectionType)

    def get_place_wanted_temperature(self, placeId: str):
        """
            method used for get the temperature wanted in a place, in °C: the one confirmed by its thermostats, the average if they are different

                return:
                    int or float (None if it is unknown: no thermostat, or no thermostat which answers)
        """
        return PlaceTool.get_place_wanted_temperature(placeId, self.get_devices())

    def set_place_wanted_temperature(self, placeId: str, temperature: float):
        """
            method used for ask a temperature to all the thermostats of a place, in °C (converted for a thermostat in °F)
            (nothing is kept in the place: the thermostats know their temperature. A disabled thermostat is ignored)

                example:
                    manager.set_place_wanted_temperature(kitchen.placeId, 19.5)

                return:
                    bool (False if the place has no thermostat, or if at least one of them refuses: the others receive the order)
        """
        success = False

        if HomeAutomationDeviceNumberValue.check_value_type_conformity(temperature):
            with self._managerLock:
                answers = []

                for thermostat in PlaceTool.get_place_thermostats(placeId, self.get_devices()):
                    if self.is_device_active(thermostat):
                        value = thermostat.get_value(HOME_AUTOMATION_VALUE_WANTED_TEMPERATURE)
                        content = temperature

                        if self.check_attribute_type_conformity(value, HomeAutomationDeviceNumberValue):
                            content = PlaceTool.convert_wanted_temperature(temperature, value.homeAutomationDeviceNumberValueUnit)

                        answers.append(self.request_value(thermostat.uuid, HOME_AUTOMATION_VALUE_WANTED_TEMPERATURE, content))

                success = answers != [] and all(answers)

        return success

    """devices methods"""
    def add_device(self, device: HomeAutomationDevice):
        """
            method used for add a device and save it: the manager uses this instance

                return:
                    bool (False if the device is locked or not conform, if it is already known, or if it can not be saved)
        """
        success = False

        with self._managerLock:
            if self.readOnly == False:
                if self.check_attribute_type_conformity(device, HomeAutomationDevice) == False or device.check_conformity() == False:
                    self.emit_device_event("failedRegister", None, "device not conform")
                elif device.readOnly:
                    self.emit_device_event("failedRegister", device, "device locked")
                elif device.uuid in self._devices or self.is_uuid_used(device):
                    self.emit_device_event("alreadyExists", device)
                elif self.is_address_used(device):
                    self.emit_device_event("alreadyExists", device, "another device has the same address")
                elif self.save_record(device) == False:
                    self.emit_device_event("failedRegister", device, "device not saved")
                else:
                    self._devices[device.uuid] = device
                    success = True
                    self.emit_device_event("registered", device)

        return success

    def remove_device(self, deviceUuid: str):
        """
            method used for remove a device, from the storage too (a part is removed from its device, see remove_part)

                return:
                    bool (False if the device is unknown, or if the storage can not be written)
        """
        success = False

        with self._managerLock:
            device = self.search_device(deviceUuid)

            if device is not None and deviceUuid not in self._devices:
                success = self.remove_part(self.get_multi_device(deviceUuid).uuid, deviceUuid)

            elif device is not None:
                if self.managerIsOpen and self._elementStorage.remove_element(deviceUuid):
                    del self._devices[deviceUuid]
                    self._deviceRecords.pop(deviceUuid, None)
                    success = True
                    self.emit_device_event("unregistered", device)
                else:
                    self.emit_device_event("failedUnregister", device, "storage not written")

        return success

    def update_device(self, deviceUuid: str, updateData: dict):
        """
            method used for change the informations of a device and save them, the device does not change if a value is bad

                example:
                    manager.update_device(lamp.uuid, {"homeAutomationDeviceName": "big lamp", "homeAutomationDevicePlaceId": kitchen.placeId})

                return:
                    bool (False if the device is unknown, if a value is bad, or if the device can not be saved)
        """
        success = False

        with self._managerLock:
            device = self.search_device(deviceUuid)

            if device is not None:
                # a part: its device is the one which is checked and saved
                wholeDevice = self.get_multi_device(deviceUuid) or device

                # if a data is bad, the device and its parts take back these values
                backups = self.get_backups(device)
                failure = ""

                try:
                    isUpdated = device.update(updateData)

                    # a part can not have another protocol or another state than its device
                    if wholeDevice is not device:
                        wholeDevice.align_parts()

                    if isUpdated == False or device.check_conformity() == False:
                        failure = "value not conform"
                    elif self.is_uuid_used(wholeDevice):
                        failure = "part already known"
                    elif self.is_address_used(wholeDevice):
                        failure = "another device has the same address"
                    elif self.save_record(device) == False:
                        failure = "device not saved"
                except Exception as error:
                    # the text of the error is not given: it can contain a private value
                    failure = type(error).__name__

                if failure == "":
                    success = True
                    self.emit_device_updated(device, backups[0][1], updateData)
                else:
                    self.restore_backups(backups)
                    self.emit_device_event("failedUpdate", device, failure)

        return success

    def save_device(self, deviceUuid: str):
        """
            method used for save a device with its last confirmed values
            (they are not saved at each change: the memory card of a Raspberry Pi would be used too quickly)

                return:
                    bool
        """
        success = False

        with self._managerLock:
            device = self.search_device(deviceUuid)

            if device is not None:
                success = self.save_record(device)

                if success:
                    self.emit_device_event("saved", device)
                else:
                    self.emit_device_event("failedSave", device)

        return success

    def save_devices(self):
        """
            method used for save all the devices with their last confirmed values, for example before the end of the program

                return:
                    bool (False if at least one device is not saved)
        """
        return all([self.save_device(device.uuid) for device in self.get_devices()])

    """parts methods"""
    def add_part(self, deviceUuid: str, part: HomeAutomationDevice):
        """
            method used for add a part to a MultiDevice and save it, for example when the protocol discovers what the device can do

                return:
                    bool (False if the device is unknown or is not a MultiDevice, or if the part is not accepted or already known)
        """
        success = False

        with self._managerLock:
            device = self.search_device(deviceUuid)

            if device is not None:
                failure = ""

                if isinstance(device, MultiDevice) == False:
                    failure = "not a multi device"
                elif self.check_attribute_type_conformity(part, HomeAutomationDevice) == False:
                    failure = "part not conform"
                elif part.uuid in self._devices or self.is_uuid_used(part):
                    failure = "part already known"
                elif device.add_part(part) == False:
                    failure = "part not accepted, or device locked"
                elif self.save_record(device) == False:
                    device.remove_part(part.uuid)
                    failure = "device not saved"

                if failure == "":
                    success = True
                    self.emit_device_event("partAdded", device, part.homeAutomationDeviceName)
                else:
                    self.emit_device_event("failedAddPart", device, failure)

        return success

    def remove_part(self, deviceUuid: str, partUuid: str):
        """
            method used for remove a part of a MultiDevice and save the device

                return:
                    bool (False if the device or the part is unknown, or if the device can not be saved)
        """
        success = False

        with self._managerLock:
            device = self.search_device(deviceUuid)

            if device is not None:
                failure = ""
                parts = HomeAutomationDeviceTool.get_device_parts(device)
                partsNames = [part.homeAutomationDeviceName for part in parts if part.uuid == partUuid]

                if partsNames == []:
                    failure = "part unknown"
                elif device.remove_part(partUuid) == False:
                    failure = "device locked"
                elif self.save_record(device) == False:
                    device.multiDeviceParts = parts
                    failure = "device not saved"

                if failure == "":
                    success = True
                    self.emit_device_event("partRemoved", device, partsNames[0])
                else:
                    self.emit_device_event("failedRemovePart", device, failure)

        return success

    """protocol methods"""
    def set_protocol_device(self, deviceUuid: str, protocolDevice: ProtocolDevice):
        """
            method used by the protocol for give to a device what it knows about it (sleep, firmware, security...), and save it
            (None: the informations of the protocol are removed. A part has none of them: only the whole device speaks)

                return:
                    bool (False if the device is unknown or is a part, or if the ProtocolDevice is not the one of its protocol)
        """
        success = False

        with self._managerLock:
            device = self.search_device(deviceUuid)

            if device is not None:
                oldProtocolDevice = device.homeAutomationDeviceProtocolDevice
                backups = self.get_backups(device)
                failure = ""

                if deviceUuid not in self._devices:
                    failure = "part of a device"
                else:
                    try:
                        device.homeAutomationDeviceProtocolDevice = protocolDevice

                        # the device can take the protocol of its ProtocolDevice: its parts too
                        if isinstance(device, MultiDevice):
                            device.align_parts()

                        if self.save_record(device) == False:
                            failure = "device not saved"
                    except Exception as error:
                        failure = type(error).__name__

                if failure == "":
                    success = True

                    if oldProtocolDevice is not None and oldProtocolDevice is not protocolDevice:
                        self.emit_protocol_event("protocolDeviceUnlinked", device, oldProtocolDevice)
                    if protocolDevice is not None:
                        self.emit_protocol_event("protocolDeviceLinked", device, protocolDevice)
                else:
                    self.restore_backups(backups)

                    if protocolDevice is None:
                        self.emit_protocol_event("failedUnlinkProtocolDevice", device, oldProtocolDevice, failure)
                    else:
                        self.emit_protocol_event("failedLinkProtocolDevice", device, protocolDevice, failure)

        return success

    def update_protocol_device(self, deviceUuid: str, updateData: dict):
        """
            method used by the protocol for change its informations about a device and save them, they do not change if a value is bad

                example:
                    manager.update_protocol_device(lamp.uuid, {"protocolDeviceFirmwareVersion": "2.3"})

                return:
                    bool (False if the device is unknown or has no ProtocolDevice, if a value is bad, or if the device can not be saved)
        """
        success = False

        with self._managerLock:
            device = self.search_device(deviceUuid)

            if device is not None:
                protocolDevice = device.homeAutomationDeviceProtocolDevice

                if protocolDevice is None:
                    self.emit_protocol_event("protocolDeviceNotFound", device)
                elif device.readOnly:
                    # a locked device only gives a copy of its ProtocolDevice
                    self.emit_protocol_event("failedChangeProtocolDeviceInformation", device, protocolDevice, "device locked")
                else:
                    backup = protocolDevice.__dict__.copy()
                    failure = ""

                    try:
                        if protocolDevice.update(updateData) == False or device.check_conformity() == False:
                            failure = "value not conform"
                        elif self.save_record(device) == False:
                            failure = "device not saved"
                    except Exception as error:
                        # the text of the error is not given: it can contain a private value
                        failure = type(error).__name__

                    if failure == "":
                        success = True

                        for name in updateData.keys():
                            oldValue = backup.get(f"_{name}")
                            newValue = protocolDevice.__dict__.get(f"_{name}")

                            # only the simple values: a list or a dict can contain a private information
                            if self.check_attribute_type_conformity(newValue, (bool, int, float, str)) and oldValue != newValue:
                                self.emit_protocol_event("protocolDeviceInformationChanged", device, protocolDevice, "", name, str(oldValue), str(newValue))
                    else:
                        protocolDevice.__dict__.clear()
                        protocolDevice.__dict__.update(backup)
                        self.emit_protocol_event("failedChangeProtocolDeviceInformation", device, protocolDevice, failure)

        return success

    """values methods"""
    def add_device_value(self, deviceUuid: str, value: HomeAutomationDeviceValue):
        """
            method used for give a new value to a device and save it, for example when the protocol discovers what the device can do

                return:
                    bool (False if the device is unknown, if the value is not conform or if its key is already used)
        """
        success = False

        with self._managerLock:
            device = self.search_device(deviceUuid)

            if device is not None:
                key = ""

                if self.check_attribute_type_conformity(value, HomeAutomationDeviceValue):
                    key = value.homeAutomationDeviceValueKey

                if device.add_value(value):
                    if self.save_record(device):
                        success = True
                    else:
                        device.remove_value(key)

                if success:
                    self.emit_device_event("valueAdded", device, valueKey=key)
                else:
                    self.emit_device_event("failedAddValue", device, valueKey=key)

        return success

    def remove_device_value(self, deviceUuid: str, key: str):
        """
            method used for remove a value of a device and save the device

                return:
                    bool (False if the device is unknown, or if it does not have the value)
        """
        success = False

        with self._managerLock:
            device, value = self.search_value(deviceUuid, key)

            if value is not None:
                values = device.homeAutomationDeviceValues

                if device.remove_value(key):
                    if self.save_record(device):
                        success = True
                    else:
                        device.homeAutomationDeviceValues = values

                if success:
                    self.emit_device_event("valueRemoved", device, valueKey=key)
                else:
                    self.emit_device_event("failedRemoveValue", device, valueKey=key)

        return success

    def request_value(self, deviceUuid: str, key: str, content):
        """
            method used for ask a new content for a value of a device: on_event receives HomeAutomationDeviceValueRequested, and the protocol sends it
            (refused if the device does not answer: the order would be done later, when nobody waits for it anymore)
            (a device can forget another order by itself: a cover which must stop forgets the position asked, the event HomeAutomationDeviceValueRequestCancelled says it)

                example:
                    manager.request_value(lamp.uuid, "brightness", 50)

                return:
                    bool (False if the device or the value is unknown, if the device does not answer or if it does not accept the content)
        """
        success = False

        with self._managerLock:
            device, value = self.search_value(deviceUuid, key)

            if value is not None:
                otherOrders = [(otherValue, otherValue.homeAutomationDeviceValueRequested) for otherValue in device.get_waiting_values() if otherValue.homeAutomationDeviceValueKey != key]

                if device.homeAutomationDeviceIsReachable == False:
                    self.emit_device_event("notReachable", device, valueKey=key)
                elif self.is_device_active(device) == False:
                    self.emit_value_event("failedRequest", device, value, value.homeAutomationDeviceValueConfirmed, None, "device disabled")
                elif value.homeAutomationDeviceValueIsWritable == False:
                    self.emit_value_event("notWritable", device, value, value.homeAutomationDeviceValueConfirmed, None)
                elif value.check_request_conformity(content) == False:
                    self.emit_value_event("requestNotConform", device, value, value.homeAutomationDeviceValueConfirmed, content)
                elif device.request_value(key, content) == False:
                    self.emit_value_event("failedRequest", device, value, value.homeAutomationDeviceValueConfirmed, content, "device or value locked")
                else:
                    success = True

                    for otherValue, otherContent in otherOrders:
                        if otherValue.is_waiting() == False:
                            self.emit_value_event("requestCancelled", device, otherValue, otherContent, None)

                    self.emit_value_event("requested", device, value, value.homeAutomationDeviceValueConfirmed, content)

        return success

    def cancel_request(self, deviceUuid: str, key: str):
        """
            method used for forget the content asked for a value of a device
            (if the protocol already sent it, the device can still do it)

                return:
                    bool (False if the device or the value is unknown, or if nothing is asked)
        """
        success = False

        with self._managerLock:
            device, value = self.search_value(deviceUuid, key)

            if value is not None:
                content = value.homeAutomationDeviceValueRequested

                if device.cancel_request(key):
                    success = True
                    self.emit_value_event("requestCancelled", device, value, content, None)

        return success

    def confirm_value(self, deviceUuid: str, key: str, content):
        """
            method used by the protocol for note the content given by a device: the device answers, it is reachable too
                - the content is the one asked: HomeAutomationDeviceValueConfirmed
                - the content is another one, somebody used the button of the device for example: HomeAutomationDeviceValueChanged
                - the content is the same as before: no event, except if it is an action (button pressed twice)
                - the class of the device can add an event which says more, see get_state_events: HomeAutomationDeviceTurnedOn, HomeAutomationDeviceDetectionStarted...

                return:
                    bool (False if the device or the value is unknown, or if the content does not have the awaited type)
        """
        success = False

        with self._managerLock:
            device, value = self.search_value(deviceUuid, key)

            if value is not None:
                oldContent = value.homeAutomationDeviceValueConfirmed
                isWaiting = value.is_waiting()

                if device.confirm_value(key, content):
                    success = True
                    self.set_device_reachable(deviceUuid)

                    if isWaiting and value.is_waiting() == False:
                        self.emit_value_event("confirmed", device, value, oldContent, value.homeAutomationDeviceValueConfirmed)
                    elif oldContent is None or value.compare_values(oldContent, value.homeAutomationDeviceValueConfirmed) == False:
                        self.emit_value_event("changed", device, value, oldContent, value.homeAutomationDeviceValueConfirmed)

                    # a secret content is never told, not even by the name of an event
                    if value.homeAutomationDeviceValueIsSecret == False:
                        self.emit_state_events(device, value, oldContent)
                else:
                    self.emit_value_event("failedConfirm", device, value, oldContent, None, "content not conform, or value locked")

        return success

    """reachability methods"""
    def set_device_reachable(self, deviceUuid: str):
        """
            method used by the protocol for note that a device gives a sign, now
            (the event HomeAutomationDeviceReachable is only created if the device did not answer before)
            (if a part gives a sign, it is the whole device which answers)

                return:
                    bool (False if the device is unknown or locked)
        """
        success = False

        with self._managerLock:
            device = self.search_device(deviceUuid)

            # a part: its device
            if device is not None and deviceUuid not in self._devices:
                device = self.get_multi_device(deviceUuid)

            if device is not None:
                wasReachable = device.homeAutomationDeviceIsReachable
                success = device.set_reachable()

                if success and wasReachable == False:
                    self.emit_device_event("reachable", device)

        return success

    def set_device_unreachable(self, deviceUuid: str, reason: str = ""):
        """
            method used by the protocol for note that a device does not answer anymore
            (reason: short text written in the event, never an address)
            (if a part does not answer, it is the whole device which does not answer)

                return:
                    bool (False if the device is unknown or locked)
        """
        success = False

        with self._managerLock:
            device = self.search_device(deviceUuid)

            # a part: its device
            if device is not None and deviceUuid not in self._devices:
                device = self.get_multi_device(deviceUuid)

            if device is not None:
                wasReachable = device.homeAutomationDeviceIsReachable
                success = device.set_unreachable()

                if success and wasReachable:
                    self.emit_device_event("unreachable", device, reason)

        return success

    """search methods"""
    def search_device(self, deviceUuid: str):
        """
            method used by the methods which change a device: a device not found is an event

                return:
                    HomeAutomationDevice (None if the manager is locked or if the device is unknown)
        """
        device = None

        if self.readOnly == False:
            device = self.get_device(deviceUuid)

            if device is None:
                self.emit_device_event("notFound")

        return device

    def search_value(self, deviceUuid: str, key: str):
        """
            method used by the methods which change a value: a device or a value not found is an event

                return:
                    tuple (HomeAutomationDevice, HomeAutomationDeviceValue) (None in place of the one which is not found)
        """
        value = None
        device = self.search_device(deviceUuid)

        if device is not None:
            value = device.get_value(key)

            if value is None:
                knownKey = ""

                # any other text is not written in the event
                if HomeAutomationDeviceValue.check_key_conformity(key):
                    knownKey = key

                self.emit_device_event("valueNotFound", device, valueKey=knownKey)

        return device, value

    def is_device_active(self, device: HomeAutomationDevice):
        """
            method used for know if a device can receive orders: a part is disabled too if its device is disabled

                return:
                    bool
        """
        multiDevice = self.get_multi_device(device.uuid)

        return device.isActive and (multiDevice is None or multiDevice.isActive)

    def is_uuid_used(self, device: HomeAutomationDevice):
        """
            method used for know if a device, or one of its parts, is already in the manager under another instance or in another device

                return:
                    bool
        """
        uuids = [device.uuid] + [part.uuid for part in HomeAutomationDeviceTool.get_device_parts(device)]
        uuidIsUsed = len(uuids) != len(set(uuids))

        for knownDevice in self.get_devices():
            # the device itself and its own parts are normal, when it is already in the manager
            if knownDevice is not device:
                knownUuids = [knownDevice.uuid] + [part.uuid for part in HomeAutomationDeviceTool.get_device_parts(knownDevice)]

                if any(uuid in knownUuids for uuid in uuids):
                    uuidIsUsed = True

        return uuidIsUsed

    def is_address_used(self, device: HomeAutomationDevice):
        """
            method used for know if another device of the manager is the same real device

                return:
                    bool
        """
        return any(knownDevice.uuid != device.uuid and HomeAutomationDeviceTool.have_same_address(knownDevice, device) for knownDevice in self.get_devices())

    """backup methods"""
    def get_backups(self, device: HomeAutomationDevice):
        """
            method used before a change for keep the informations of a device and of its parts

                return:
                    list(tuple (HomeAutomationDevice, dict)) (the device is the first one)
        """
        return [(changed, changed.__dict__.copy()) for changed in [device] + HomeAutomationDeviceTool.get_device_parts(device)]

    def restore_backups(self, backups: list):
        """
            method used after a refused change for give back to a device and to its parts their informations, see get_backups

                return:
                    None
        """
        for changed, backup in backups:
            changed.__dict__.clear()
            changed.__dict__.update(backup)

    """storage methods"""
    def save_record(self, device: HomeAutomationDevice):
        """
            method used for write a device in the storage, without event (a part: its whole device is written)

                return:
                    bool
        """
        success = False

        if self.managerIsOpen:
            device = self.get_multi_device(device.uuid) or device
            record = HomeAutomationDeviceTool.get_device_record(device, self._deviceRecords.get(device.uuid))

            if record != {} and self._elementStorage.save_element(record):
                self._deviceRecords[device.uuid] = record
                success = True

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import HomeAutomationDevice)

                return:
                    dict ({operation: class})
        """
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceRegistered import HomeAutomationDeviceRegistered
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceUnregistered import HomeAutomationDeviceUnregistered
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceSaved import HomeAutomationDeviceSaved
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceUpdated import HomeAutomationDeviceUpdated
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceReachable import HomeAutomationDeviceReachable
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceUnreachable import HomeAutomationDeviceUnreachable
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceValueAdded import HomeAutomationDeviceValueAdded
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDevicePartAdded import HomeAutomationDevicePartAdded
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceValueRemoved import HomeAutomationDeviceValueRemoved
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDevicePartRemoved import HomeAutomationDevicePartRemoved
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceButtonPressed import HomeAutomationDeviceButtonPressed
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceTurnedOn import HomeAutomationDeviceTurnedOn
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceTurnedOff import HomeAutomationDeviceTurnedOff
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDetectionStarted import HomeAutomationDeviceDetectionStarted
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDetectionEnded import HomeAutomationDeviceDetectionEnded
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceOpened import HomeAutomationDeviceOpened
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceClosed import HomeAutomationDeviceClosed
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDoorLocked import HomeAutomationDeviceDoorLocked
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDoorUnlocked import HomeAutomationDeviceDoorUnlocked
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceLockJammed import HomeAutomationDeviceLockJammed
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceHeatingStarted import HomeAutomationDeviceHeatingStarted
        from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceHeatingEnded import HomeAutomationDeviceHeatingEnded
        from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequested import HomeAutomationDeviceValueRequested
        from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequestCancelled import HomeAutomationDeviceValueRequestCancelled
        from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueConfirmed import HomeAutomationDeviceValueConfirmed
        from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueChanged import HomeAutomationDeviceValueChanged
        from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceLinked import ProtocolDeviceLinked
        from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceUnlinked import ProtocolDeviceUnlinked
        from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceInformationChanged import ProtocolDeviceInformationChanged
        from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedLinkProtocolDevice import FailedLinkProtocolDevice
        from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedUnlinkProtocolDevice import FailedUnlinkProtocolDevice
        from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedChangeProtocolDeviceInformation import FailedChangeProtocolDeviceInformation
        from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.protocolDeviceNotFound import ProtocolDeviceNotFound
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceAlreadyExists import HomeAutomationDeviceAlreadyExists
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceNotFound import HomeAutomationDeviceNotFound
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceNotReachable import HomeAutomationDeviceNotReachable
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceValueNotFound import HomeAutomationDeviceValueNotFound
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedAddHomeAutomationDeviceValue import FailedAddHomeAutomationDeviceValue
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedAddHomeAutomationDevicePart import FailedAddHomeAutomationDevicePart
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedRemoveHomeAutomationDeviceValue import FailedRemoveHomeAutomationDeviceValue
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedRemoveHomeAutomationDevicePart import FailedRemoveHomeAutomationDevicePart
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.failedUpdateHomeAutomationDevice import FailedUpdateHomeAutomationDevice
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedLoadHomeAutomationDevice import FailedLoadHomeAutomationDevice
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedSaveHomeAutomationDevice import FailedSaveHomeAutomationDevice
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedRegisterHomeAutomationDevice import FailedRegisterHomeAutomationDevice
        from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedUnregisterHomeAutomationDevice import FailedUnregisterHomeAutomationDevice
        from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueNotWritable import HomeAutomationDeviceValueNotWritable
        from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueRequestNotConform import HomeAutomationDeviceValueRequestNotConform
        from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.failedRequestHomeAutomationDeviceValue import FailedRequestHomeAutomationDeviceValue
        from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.failedConfirmHomeAutomationDeviceValue import FailedConfirmHomeAutomationDeviceValue

        return {
            **HomeAutomationManager.get_event_classes(self),
            "registered": HomeAutomationDeviceRegistered,
            "unregistered": HomeAutomationDeviceUnregistered,
            "saved": HomeAutomationDeviceSaved,
            "updated": HomeAutomationDeviceUpdated,
            "reachable": HomeAutomationDeviceReachable,
            "unreachable": HomeAutomationDeviceUnreachable,
            "valueAdded": HomeAutomationDeviceValueAdded,
            "valueRemoved": HomeAutomationDeviceValueRemoved,
            "partAdded": HomeAutomationDevicePartAdded,
            "partRemoved": HomeAutomationDevicePartRemoved,
            "buttonPressed": HomeAutomationDeviceButtonPressed,
            "turnedOn": HomeAutomationDeviceTurnedOn,
            "turnedOff": HomeAutomationDeviceTurnedOff,
            "detectionStarted": HomeAutomationDeviceDetectionStarted,
            "detectionEnded": HomeAutomationDeviceDetectionEnded,
            "deviceOpened": HomeAutomationDeviceOpened,
            "deviceClosed": HomeAutomationDeviceClosed,
            "doorLocked": HomeAutomationDeviceDoorLocked,
            "doorUnlocked": HomeAutomationDeviceDoorUnlocked,
            "lockJammed": HomeAutomationDeviceLockJammed,
            "heatingStarted": HomeAutomationDeviceHeatingStarted,
            "heatingEnded": HomeAutomationDeviceHeatingEnded,
            "requested": HomeAutomationDeviceValueRequested,
            "requestCancelled": HomeAutomationDeviceValueRequestCancelled,
            "confirmed": HomeAutomationDeviceValueConfirmed,
            "changed": HomeAutomationDeviceValueChanged,
            "alreadyExists": HomeAutomationDeviceAlreadyExists,
            "notFound": HomeAutomationDeviceNotFound,
            "notReachable": HomeAutomationDeviceNotReachable,
            "valueNotFound": HomeAutomationDeviceValueNotFound,
            "failedAddValue": FailedAddHomeAutomationDeviceValue,
            "failedRemoveValue": FailedRemoveHomeAutomationDeviceValue,
            "failedAddPart": FailedAddHomeAutomationDevicePart,
            "failedRemovePart": FailedRemoveHomeAutomationDevicePart,
            "failedUpdate": FailedUpdateHomeAutomationDevice,
            "failedLoad": FailedLoadHomeAutomationDevice,
            "failedSave": FailedSaveHomeAutomationDevice,
            "failedRegister": FailedRegisterHomeAutomationDevice,
            "failedUnregister": FailedUnregisterHomeAutomationDevice,
            "notWritable": HomeAutomationDeviceValueNotWritable,
            "requestNotConform": HomeAutomationDeviceValueRequestNotConform,
            "failedRequest": FailedRequestHomeAutomationDeviceValue,
            "failedConfirm": FailedConfirmHomeAutomationDeviceValue,
            "protocolDeviceLinked": ProtocolDeviceLinked,
            "protocolDeviceUnlinked": ProtocolDeviceUnlinked,
            "protocolDeviceInformationChanged": ProtocolDeviceInformationChanged,
            "failedLinkProtocolDevice": FailedLinkProtocolDevice,
            "failedUnlinkProtocolDevice": FailedUnlinkProtocolDevice,
            "failedChangeProtocolDeviceInformation": FailedChangeProtocolDeviceInformation,
            "protocolDeviceNotFound": ProtocolDeviceNotFound
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the device and the key of the value
            (never an address or a content: the events do not have the address, and a content can be private)

                return:
                    str
        """
        text = HomeAutomationManager.get_event_text(self, event)
        # an event about a ProtocolDevice has the name of its device in its extraData
        name = getattr(event, "targetHomeAutomationDeviceName", "") or event.extraData.get("homeAutomationDeviceName", "")
        # the two families of events do not give the same name to the key
        key = getattr(event, "targetHomeAutomationDeviceValueKey", "") or getattr(event, "homeAutomationDeviceValueKey", "")

        if key != "":
            name = f"{name}, {key}"

        if name != "":
            text = f"{event.event}: {name}"

            if event.subEvent != "":
                text = f"{text} ({event.subEvent})"

        return text

    def set_event_multi_device(self, event: Event, device: HomeAutomationDevice):
        """
            method used for write in the extraData of an event about a part the uuid and the name of its device

                example of extraData:
                    {"multiDeviceUuid": "...", "multiDeviceName": "double relay"}

                return:
                    None
        """
        multiDevice = self.get_multi_device(device.uuid)

        if multiDevice is not None:
            event.extraData = {**event.extraData, "multiDeviceUuid": multiDevice.uuid, "multiDeviceName": multiDevice.homeAutomationDeviceName}

    def emit_device_event(self, operation: str, device: HomeAutomationDevice = None, subEvent: str = "", valueKey: str = ""):
        """
            method used for create an event about a device and emit it: it is written in the log and given to on_event
                - device: None if the device is unknown
                - valueKey: key of the value concerned, only for the events which contain it

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)

        if device is not None:
            event.set_target_from_instance(device)
            self.set_event_multi_device(event, device)

        if valueKey != "":
            event.homeAutomationDeviceValueKey = valueKey

        return self.emit_event(event)

    def emit_protocol_event(self, operation: str, device: HomeAutomationDevice, protocolDevice: ProtocolDevice = None, subEvent: str = "", attributeName: str = "", oldValue: str = "", newValue: str = ""):
        """
            method used for create an event about the ProtocolDevice of a device and emit it, its extraData contains the uuid and the name of the device

                example of extraData:
                    {"homeAutomationDeviceUuid": "...", "homeAutomationDeviceName": "lamp"}

                return:
                    bool (False if on_event failed)
        """
        extraData = {"homeAutomationDeviceUuid": device.uuid, "homeAutomationDeviceName": device.homeAutomationDeviceName}
        event = self.get_event_classes()[operation](subEvent=subEvent, protocolDeviceAttributeName=attributeName, protocolDeviceOldValue=oldValue, protocolDeviceNewValue=newValue, extraData=extraData, sourceName=self.sourceName, readOnly=False)

        # a bad ProtocolDevice refused by a device is not the target: only its device is known
        event.set_target_from_instance(protocolDevice)

        return self.emit_event(event)

    def emit_value_event(self, operation: str, device: HomeAutomationDevice, value: HomeAutomationDeviceValue, oldContent, newContent, subEvent: str = ""):
        """
            method used for create an event about a value of a device and emit it: it contains the old content and the new one, except if the value is secret

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)

        # a content of a bad type can not be written in the event
        if newContent is not None and HomeAutomationDeviceValue.check_value_type_conformity(newContent) == False:
            newContent = None

        event.set_change(value, oldContent, newContent)
        event.set_device(device)
        self.set_event_multi_device(event, device)

        return self.emit_event(event)

    def emit_state_events(self, device: HomeAutomationDevice, value: HomeAutomationDeviceValue, oldContent):
        """
            method used for create the events which describe the change of a content, asked to the class of the device: light turned on, motion detected, button pressed...
            (an error in the class of a mod, or an unknown name of event, does not stop the manager)

                return:
                    bool (False if an event can not be created, or if on_event failed)
        """
        success = True
        key = value.homeAutomationDeviceValueKey
        newContent = value.homeAutomationDeviceValueConfirmed
        subEvent = ""

        # a text says what was done, example: the gesture on a button
        if self.check_attribute_type_conformity(newContent, str):
            subEvent = newContent

        try:
            isChanged = oldContent is None or value.compare_values(oldContent, newContent) == False

            if isChanged or device.is_momentary_value(key):
                for operation in device.get_state_events(key, oldContent, newContent):
                    if self.emit_device_event(operation, device, subEvent=subEvent, valueKey=key) == False:
                        success = False

        except Exception as error:
            success = False

        return success

    def emit_device_updated(self, device: HomeAutomationDevice, oldAttributes: dict, updateData: dict):
        """
            method used by update_device for create the event of the changed informations, with their old and new values in its extraData
            (the address and the other hidden informations of the device are never in the event)

                example of extraData:
                    {"oldValues": {"homeAutomationDeviceName": "lamp"}, "newValues": {"homeAutomationDeviceName": "big lamp"}}

                return:
                    bool (False if on_event failed)
        """
        changes = {"oldValues": {}, "newValues": {}}

        names = list(updateData.keys())

        # the role can follow another information: the type of a cover for example
        if "homeAutomationDeviceRole" not in names:
            names.append("homeAutomationDeviceRole")

        for name in names:
            oldValue = oldAttributes.get(f"_{name}")
            newValue = device.__dict__.get(f"_{name}")

            # only the simple values: a list or a dict can contain a private information
            if name not in device.get_hidden_attributes_names() and self.check_attribute_type_conformity(newValue, (bool, int, float, str)) and oldValue != newValue:
                changes["oldValues"][name] = oldValue
                changes["newValues"][name] = newValue

        event = self.get_event_classes()["updated"](extraData=changes, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_instance(device)
        self.set_event_multi_device(event, device)

        return self.emit_event(event)

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{HomeAutomationManager.__str__(self)}\
                devicesCount: {self.devicesCount}\n")
        else:
            return NOT_CONFORM_TEXT
