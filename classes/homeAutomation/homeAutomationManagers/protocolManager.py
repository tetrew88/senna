"""extra import"""
import threading
import time

"""core imports"""
from globalValues import PROTOCOL_CONNECTION_LOST
from globalValues import PROTOCOL_SEARCH_DURATION
from globalValues import PROTOCOL_STOPPED
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.homeAutomation.homeAutomationManagers.homeAutomationManager import *
from classes.homeAutomation.protocols.protocol import Protocol
from classes.storages.elementStorage import ElementStorage

"""basic values"""
BASIC_DESCRIPTION = "instance of protocol manager"
BASIC_CLASS_DESCRIPTION = "class which manages the protocols of a program: list, choices of the user, start, stop, orders for the devices"

class ProtocolManager(HomeAutomationManager):
    """
        class which manages the protocols of a program: list, choices of the user, start, stop, orders for the devices

            each protocol can be activated or disabled by the user, his choice is saved: start_protocols only starts the active ones
            there is only one protocol by name: a device knows its protocol by its homeAutomationDeviceProtocolName

            the program gives to treat_event the events of the HomeAutomationDeviceManager: each order is then sent by the protocol of the device
            the orders of a protocol are sent one after the other in their own thread: a slow protocol never blocks the devices or the other protocols

            the protocol of a mod which is disabled is not loaded, its record stays in the storage: it comes back with its mod

            example:
                class MyDeviceManager(HomeAutomationDeviceManager):
                    def on_event(self, event):
                        protocolManager.treat_event(event)

                storage = EncryptedElementStorage(storageName="protocols", storagePath=EncryptedElementStorage.get_storage_path("protocols", "protocols.sen"))
                storage.open()

                protocolManager = ProtocolManager(managerName="protocols", logFilePath="logs/protocols.log", readOnly=False)
                protocolManager.set_device_manager(deviceManager)
                protocolManager.open(storage)

                if protocolManager.get_protocol_by_name("garden") is None:
                    protocolManager.add_protocol(GardenProtocol(protocolName="garden", readOnly=False))

                protocolManager.start_protocols()
                protocolManager.activate_protocol(protocolManager.get_protocol_by_name("garden").uuid)      -> asked by the user
                deviceManager.request_value(lamp.uuid, "on", True)      -> sent by the protocol of the lamp

                protocolManager.start_search(protocolManager.get_protocol_by_name("garden").uuid)      -> search of new devices
                newDevice = protocolManager.get_new_devices()[0]
                protocolManager.accept_new_device(newDevice.uuid, {"homeAutomationDeviceName": "garden pump", "homeAutomationDevicePlaceId": garden.placeId})

            security:
                the settings of a protocol can contain the keys of its network: they are never in the log, in an event or in an error
                they are in the storage: it must be encrypted

            heritage:
                MainClass
                ElementManager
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
                    protocolsCount: number of protocols known by the manager (int) (readonly)
                    startedProtocolsCount: number of protocols connected to their hardware (int) (readonly)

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
                    get_protocol_classes: method used for get the classes of protocols which can be added: the daughters of Protocol already imported, the ones of the mods too (return: dict ({name of the class: class}))
                    get_protocol_record: method used for get the dict to save for a protocol: its settings and the name of its class (return: dict ({} if the protocol is not conform))
                    build_protocol: method used for build again a protocol from its record: it is stopped (return: Protocol (None if the record is damaged, or if the class of the mod is not loaded))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProtocolManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProtocolManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProtocolManager)

                opening methods:
                    open: method used for choose where the protocols are kept, then read them: nothing is started, see start_protocols (return: bool (False if the class is locked or if the storage is not ready))
                    load_protocols: method used for read the protocols of the storage, the ones of the manager are replaced (return: bool (False if the protocols can not be read, or if one is not stopped: the ones of the manager do not change))
                    set_device_manager: method used for give the manager of the devices to all the protocols, and to the ones which will be added (return: bool (False if the class is locked, if a protocol is not stopped, or if it is not a HomeAutomationDeviceManager))
                    get_device_manager: method used for get the manager of the devices given to the protocols (return: HomeAutomationDeviceManager (None if it is not given))

                get methods:
                    get_protocol: method used for get a protocol: it is the instance used by the manager, it shows its status as soon as it changes (return: Protocol (None if the protocol is unknown))
                    get_protocol_by_name: method used for get a protocol from its name, example: "zwave" (return: Protocol (None if the name is unknown))
                    get_protocols: method used for get all the protocols, in the order of the alphabet (return: list(Protocol))
                    get_active_protocols: method used for get the protocols wanted by the user, in the order of the alphabet (return: list(Protocol))
                    get_started_protocols: method used for get the protocols connected to their hardware, in the order of the alphabet (return: list(Protocol))
                    get_device_protocol: method used for get the protocol which speaks to a device, or to a part of a device (return: Protocol (None if the device or its protocol is unknown))
                    are_protocols_stopped: method used for know if no protocol uses its hardware (return: bool)

                protocols methods:
                    add_protocol: method used for add a protocol and save it: the manager uses this instance, and gives it the manager of the devices (return: bool (False if the protocol is locked, not stopped or not conform, if its name is already used, or if it can not be saved))
                    link_protocol: method used by add_protocol and load_protocols for put a protocol in the list, follow its events and give it the manager of the devices (return: None)
                    remove_protocol: method used for remove a protocol, from the storage too: it is stopped before (return: bool (False if the protocol is unknown or can not stop, or if the storage can not be written))
                    update_protocol: method used for change the settings of a protocol and save them, the protocol does not change if a value is bad (return: bool (False if the protocol is unknown or not stopped, if a value is bad, if the name is already used, or if it can not be saved))

                activation methods:
                    activate_protocol: method used when the user wants a protocol: his choice is saved, then the protocol starts (return: bool (False if the protocol is unknown, or if the choice can not be saved. See protocolIsStarted for the start))
                    disable_protocol: method used when the user does not want a protocol anymore: it is stopped, then his choice is saved (return: bool (False if the protocol is unknown or can not stop, or if the choice can not be saved))

                starting methods:
                    start_protocol: method used for start an active protocol, for example after a lost connection (return: bool (False if the protocol is unknown, disabled or already started, or if its hardware does not answer))
                    start_protocols: method used at the start of the program for start all the protocols wanted by the user (return: bool (False if at least one active protocol is not started))
                    stop_protocol: method used for stop a protocol until the next start: the choice of the user does not change, see disable_protocol (return: bool (False if the protocol is unknown or not started, or if its hardware can not be closed))
                    stop_protocols: method used at the end of the program for close the hardware of all the protocols (return: bool (False if at least one protocol is not stopped))
                    release_protocol: method used by the methods which need a stopped protocol: it is stopped if it is not already (return: bool (True if the protocol is stopped))

                new devices methods:
                    start_search: method used for search the new devices of a protocol, the search stops alone at the end of the duration (return: bool (False if the protocol is unknown or not started, or if it can not search))
                    stop_search: method used for stop the search of a protocol before the end of its duration (return: bool (False if the protocol is unknown, if it does not search, or if its hardware still searches))
                    get_searching_protocols: method used for get the protocols which search new devices now, in the order of the alphabet (return: list(Protocol))
                    get_new_devices: method used for get the devices found by all the protocols, which wait for the choice of the user (return: list(HomeAutomationDevice))
                    get_new_device_protocol: method used for get the protocol which found a new device (return: Protocol (None if no protocol found this device))
                    accept_new_device: method used when the user wants a device found: it receives its name, its place... then it joins the devices (return: bool (False if the device is unknown, if a value is bad, or if the device can not be saved: it still waits))
                    refuse_new_device: method used when the user does not want a device found: it is not given anymore until the next search (return: bool (False if the device is unknown))
                    search_new_device_protocol: method used by accept_new_device and refuse_new_device: a device not found is an event (return: Protocol (None if the manager is locked or if no protocol found this device))

                orders methods:
                    treat_event: method used for give an event of the HomeAutomationDeviceManager to the protocols: a content asked is sent to its device (return: bool (True if the event is an order and if its protocol will send it))
                    add_order: method used by treat_event for put an order after the other ones of its protocol (return: None)
                    send_orders: method executed in the thread of a protocol: it sends its orders one after the other, and ends when there are no more (return: None)
                    take_order: method used by send_orders for take the next order of a protocol: without order, its thread is forgotten (return: tuple (uuid of the device, key of the value) (None if there is no order))
                    wait_orders: method used for wait until all the orders have left, for example before the end of the program (return: bool (False if orders still wait))

                search methods:
                    search_protocol: method used by the methods which use a protocol: a protocol not found is an event (return: Protocol (None if the manager is locked or if the protocol is unknown))

                storage methods:
                    save_record: method used for write a protocol in the storage, without event (return: bool)

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({name of the operation: class of the event}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the protocol and of the device (return: str)
                    emit_protocol_event: method used for create an event about a protocol and emit it: it is written in the log and given to on_event (return: bool (False if on_event failed))

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "ProtocolManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProtocolManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # protocols of the manager: {uuid of the protocol: Protocol}. They are saved by the storage, never with the manager
            self._protocols = {}
            self._deviceManager = None

            # orders which wait for their protocol: {uuid of the protocol: [(uuid of the device, key of the value)]}, and the threads which send them
            self._waitingOrders = {}
            self._orderThreads = {}

            # lock of the orders, never kept while a protocol works: the thread of its hardware can give an event at the same time
            self._ordersLock = threading.RLock()

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_protocol_classes():
        """
            method used for get the classes of protocols which can be added: the daughters of Protocol already imported, the ones of the mods too

                return:
                    dict ({name of the class: class})
        """
        protocolClasses = {}
        classesToSearch = Protocol.__subclasses__()

        while classesToSearch != []:
            currentClass = classesToSearch.pop(0)
            protocolClasses[currentClass.__name__] = currentClass

            # __subclasses__: gives the direct daughters of a class, their own daughters are searched after
            classesToSearch = classesToSearch + currentClass.__subclasses__()

        return protocolClasses

    @staticmethod
    def get_protocol_record(protocol: Protocol):
        """
            method used for get the dict to save for a protocol: its settings and the name of its class

                return:
                    dict ({} if the protocol is not conform)
        """
        record = {}

        try:
            protocolData = protocol.to_dict()

            if protocolData != {}:
                record = {
                    "uuid": protocol.uuid,
                    "protocolClassName": type(protocol).__name__,
                    "protocolData": protocolData
                }
        except Exception as error:
            # error in the to_dict of a mod
            record = {}

        return record

    @staticmethod
    def build_protocol(record: dict):
        """
            method used for build again a protocol from its record: it is stopped

                return:
                    Protocol (None if the record is damaged, or if the class of the mod is not loaded)
        """
        protocol = None

        try:
            protocolClass = ProtocolManager.get_protocol_classes().get(record["protocolClassName"])

            if protocolClass is not None:
                protocol = protocolClass.__init_from_dict__({**record["protocolData"], "readOnly": False})

            # another uuid: the record is mixed with the one of another protocol
            if protocol is not None and protocol.uuid != record["uuid"]:
                protocol = None
        except Exception as error:
            protocol = None

        return protocol

    ###Properties###
    @property
    def protocolsCount(self):
        return len(self._protocols)

    @protocolsCount.setter
    def protocolsCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def startedProtocolsCount(self):
        return len(self.get_started_protocols())

    @startedProtocolsCount.setter
    def startedProtocolsCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """opening methods"""
    def open(self, storage: ElementStorage):
        """
            method used for choose where the protocols are kept, then read them: nothing is started, see start_protocols

                return:
                    bool (False if the class is locked or if the storage is not ready)
        """
        success = False

        with self._managerLock:
            if HomeAutomationManager.open(self, storage):
                success = self.load_protocols()

        return success

    def load_protocols(self):
        """
            method used for read the protocols of the storage, the ones of the manager are replaced
                - a damaged protocol, or the one of a disabled mod, is signaled and not loaded: it stays in the storage

                return:
                    bool (False if the protocols can not be read, or if one is not stopped: the ones of the manager do not change)
        """
        success = False

        with self._managerLock:
            if self.readOnly == False and self.managerIsOpen:
                records = self._elementStorage.read_elements()

                if self.are_protocols_stopped() == False:
                    self.emit_protocol_event("failedLoad", None, "protocol not stopped")
                elif records is None:
                    self.emit_protocol_event("failedLoad", None, "storage not read")
                else:
                    success = True

                    # the replaced protocols are not followed anymore
                    for protocol in self.get_protocols():
                        protocol.set_protocol_manager(None)

                    self._protocols = {}

                    for record in records:
                        protocol = self.build_protocol(record)

                        if protocol is None:
                            self.emit_protocol_event("failedLoad", None, "damaged record, or class not loaded")
                        elif self.get_protocol_by_name(protocol.protocolName) is not None:
                            self.emit_protocol_event("failedLoad", protocol, "another protocol has the same name")
                        else:
                            self.link_protocol(protocol)

        return success

    def set_device_manager(self, deviceManager: HomeAutomationDeviceManager):
        """
            method used for give the manager of the devices to all the protocols, and to the ones which will be added

                return:
                    bool (False if the class is locked, if a protocol is not stopped, or if it is not a HomeAutomationDeviceManager)
        """
        success = False

        with self._managerLock:
            if self.readOnly == False and self.check_attribute_type_conformity(deviceManager, HomeAutomationDeviceManager):
                if self.are_protocols_stopped():
                    self._deviceManager = deviceManager
                    success = True

                    for protocol in self.get_protocols():
                        protocol.set_device_manager(deviceManager)

        return success

    def get_device_manager(self):
        """
            method used for get the manager of the devices given to the protocols

                return:
                    HomeAutomationDeviceManager (None if it is not given)
        """
        return self._deviceManager

    """get methods"""
    def get_protocol(self, protocolUuid: str):
        """
            method used for get a protocol: it is the instance used by the manager, it shows its status as soon as it changes
            (use the methods of the manager for change it: they create the events and save it)

                return:
                    Protocol (None if the protocol is unknown)
        """
        protocol = None

        if self.check_attribute_type_conformity(protocolUuid, str):
            protocol = self._protocols.get(protocolUuid)

        return protocol

    def get_protocol_by_name(self, protocolName: str):
        """
            method used for get a protocol from its name, example: "zwave"

                return:
                    Protocol (None if the name is unknown)
        """
        foundProtocol = None

        for protocol in self.get_protocols():
            if protocol.protocolName == protocolName:
                foundProtocol = protocol
                break

        return foundProtocol

    def get_protocols(self):
        """
            method used for get all the protocols, in the order of the alphabet

                return:
                    list(Protocol)
        """
        # copy: another thread can add a protocol at the same time
        return sorted(self._protocols.copy().values(), key=lambda protocol: protocol.protocolName.casefold())

    def get_active_protocols(self):
        """
            method used for get the protocols wanted by the user, in the order of the alphabet

                return:
                    list(Protocol)
        """
        return [protocol for protocol in self.get_protocols() if protocol.isActive]

    def get_started_protocols(self):
        """
            method used for get the protocols connected to their hardware, in the order of the alphabet

                return:
                    list(Protocol)
        """
        return [protocol for protocol in self.get_protocols() if protocol.protocolIsStarted]

    def get_device_protocol(self, deviceUuid: str):
        """
            method used for get the protocol which speaks to a device, or to a part of a device

                return:
                    Protocol (None if the device or its protocol is unknown)
        """
        protocol = None

        if self._deviceManager is not None:
            device = self._deviceManager.get_device(deviceUuid)

            if device is not None:
                protocol = self.get_protocol_by_name(device.homeAutomationDeviceProtocolName)

        return protocol

    def are_protocols_stopped(self):
        """
            method used for know if no protocol uses its hardware

                return:
                    bool
        """
        return all([protocol.protocolStatus == PROTOCOL_STOPPED for protocol in self.get_protocols()])

    """protocols methods"""
    def add_protocol(self, protocol: Protocol):
        """
            method used for add a protocol and save it: the manager uses this instance, and gives it the manager of the devices
            (it is not started: see activate_protocol and start_protocol)

                return:
                    bool (False if the protocol is locked, not stopped or not conform, if its name is already used, or if it can not be saved)
        """
        success = False

        with self._managerLock:
            if self.readOnly == False:
                if self.check_attribute_type_conformity(protocol, Protocol) == False or protocol.check_conformity() == False:
                    self.emit_protocol_event("failedRegister", None, "protocol not conform")
                elif protocol.readOnly:
                    self.emit_protocol_event("failedRegister", protocol, "protocol locked")
                elif protocol.protocolName == "":
                    self.emit_protocol_event("failedRegister", protocol, "protocol without name")
                elif protocol.uuid in self._protocols or self.get_protocol_by_name(protocol.protocolName) is not None:
                    self.emit_protocol_event("alreadyExists", protocol)
                elif protocol.protocolStatus != PROTOCOL_STOPPED:
                    self.emit_protocol_event("failedRegister", protocol, "protocol not stopped")
                elif self.save_record(protocol) == False:
                    self.emit_protocol_event("failedRegister", protocol, "protocol not saved")
                else:
                    self.link_protocol(protocol)
                    success = True
                    self.emit_protocol_event("registered", protocol)

        return success

    def link_protocol(self, protocol: Protocol):
        """
            method used by add_protocol and load_protocols for put a protocol in the list, follow its events and give it the manager of the devices

                return:
                    None
        """
        self._protocols[protocol.uuid] = protocol
        protocol.set_protocol_manager(self)

        if self._deviceManager is not None:
            protocol.set_device_manager(self._deviceManager)

    def remove_protocol(self, protocolUuid: str):
        """
            method used for remove a protocol, from the storage too: it is stopped before
            (its devices stay in their manager, without protocol for speak to them)

                return:
                    bool (False if the protocol is unknown or can not stop, or if the storage can not be written)
        """
        success = False
        protocol = self.search_protocol(protocolUuid)

        if protocol is not None:
            # out of the lock: the hardware can need time for stop
            isStopped = self.release_protocol(protocol)

            with self._managerLock:
                if isStopped == False:
                    self.emit_protocol_event("failedUnregister", protocol, "protocol not stopped")
                elif self.managerIsOpen and self._elementStorage.remove_element(protocolUuid):
                    self._protocols.pop(protocolUuid, None)
                    protocol.set_protocol_manager(None)
                    success = True
                    self.emit_protocol_event("unregistered", protocol)
                else:
                    self.emit_protocol_event("failedUnregister", protocol, "storage not written")

        return success

    def update_protocol(self, protocolUuid: str, updateData: dict):
        """
            method used for change the settings of a protocol and save them, the protocol does not change if a value is bad
            (the event only gives the names of the changed settings: a value can be a key of the network)

                return:
                    bool (False if the protocol is unknown or not stopped, if a value is bad, if the name is already used, or if it can not be saved)
        """
        success = False

        with self._managerLock:
            protocol = self.search_protocol(protocolUuid)

            if protocol is not None:
                # if a data is bad, the protocol takes back these values
                backup = protocol.__dict__.copy()
                failure = ""

                if protocol.protocolStatus != PROTOCOL_STOPPED:
                    failure = "protocol not stopped"
                else:
                    try:
                        if protocol.update(updateData) == False or protocol.check_conformity() == False:
                            failure = "value not conform"
                        elif protocol.protocolName == "":
                            failure = "protocol without name"
                        elif [other for other in self.get_protocols() if other is not protocol and other.protocolName == protocol.protocolName] != []:
                            failure = "another protocol has the same name"
                        elif self.save_record(protocol) == False:
                            failure = "protocol not saved"
                    except Exception as error:
                        # the text of the error is not given: it can contain a private value
                        failure = type(error).__name__

                if failure == "":
                    success = True
                    changedNames = [name for name in updateData.keys() if f"_{name}" in backup and backup[f"_{name}"] != protocol.__dict__[f"_{name}"]]
                    self.emit_protocol_event("updated", protocol, extraData={"changedAttributes": changedNames})
                else:
                    if protocol.protocolStatus == PROTOCOL_STOPPED:
                        protocol.__dict__.update(backup)

                    self.emit_protocol_event("failedUpdate", protocol, failure)

        return success

    """activation methods"""
    def activate_protocol(self, protocolUuid: str):
        """
            method used when the user wants a protocol: his choice is saved, then the protocol starts
            (if the hardware does not answer, the protocol stays active: it will be started by the ProtocolMonitor, or by the next start_protocols)

                return:
                    bool (False if the protocol is unknown, or if the choice can not be saved. See protocolIsStarted for the start)
        """
        success = False

        with self._managerLock:
            protocol = self.search_protocol(protocolUuid)

            if protocol is not None:
                wasActive = protocol.isActive

                if protocol.activate() and self.save_record(protocol):
                    success = True

                    if wasActive == False:
                        self.emit_protocol_event("activated", protocol)
                else:
                    protocol._isActive = wasActive
                    self.emit_protocol_event("failedActivate", protocol, "choice not saved")

        # out of the lock: the hardware can need time for start
        if success and self._deviceManager is not None:
            protocol.start()

        return success

    def disable_protocol(self, protocolUuid: str):
        """
            method used when the user does not want a protocol anymore: it is stopped, then his choice is saved

                return:
                    bool (False if the protocol is unknown or can not stop, or if the choice can not be saved)
        """
        success = False
        protocol = self.search_protocol(protocolUuid)

        if protocol is not None:
            wasActive = protocol.isActive

            # out of the lock: the hardware can need time for stop
            isDisabled = protocol.disable()

            with self._managerLock:
                if isDisabled == False:
                    self.emit_protocol_event("failedDisable", protocol, "protocol not stopped")
                elif self.save_record(protocol) == False:
                    protocol._isActive = wasActive
                    self.emit_protocol_event("failedDisable", protocol, "choice not saved")
                else:
                    success = True

                    if wasActive:
                        self.emit_protocol_event("disabled", protocol)

        return success

    """starting methods"""
    def start_protocol(self, protocolUuid: str):
        """
            method used for start an active protocol, for example after a lost connection

                return:
                    bool (False if the protocol is unknown, disabled or already started, or if its hardware does not answer)
        """
        success = False
        protocol = self.search_protocol(protocolUuid)

        if protocol is not None:
            success = protocol.start()

        return success

    def start_protocols(self):
        """
            method used at the start of the program for start all the protocols wanted by the user
            (a protocol which does not start never prevents the other ones from starting)

                return:
                    bool (False if at least one active protocol is not started)
        """
        success = False

        if self.readOnly == False:
            for protocol in self.get_active_protocols():
                if protocol.protocolStatus in (PROTOCOL_STOPPED, PROTOCOL_CONNECTION_LOST):
                    protocol.start()

            success = all([protocol.protocolIsStarted for protocol in self.get_active_protocols()])

        return success

    def stop_protocol(self, protocolUuid: str):
        """
            method used for stop a protocol until the next start: the choice of the user does not change, see disable_protocol

                return:
                    bool (False if the protocol is unknown or not started, or if its hardware can not be closed)
        """
        success = False
        protocol = self.search_protocol(protocolUuid)

        if protocol is not None:
            success = protocol.stop()

        return success

    def stop_protocols(self):
        """
            method used at the end of the program for close the hardware of all the protocols

                return:
                    bool (False if at least one protocol is not stopped)
        """
        success = False

        if self.readOnly == False:
            success = all([self.release_protocol(protocol) for protocol in self.get_protocols()])

        return success

    def release_protocol(self, protocol: Protocol):
        """
            method used by the methods which need a stopped protocol: it is stopped if it is not already

                return:
                    bool (True if the protocol is stopped)
        """
        return (protocol.protocolStatus == PROTOCOL_STOPPED and protocol.protocolNeedsStart == False) or protocol.stop()

    """new devices methods"""
    def start_search(self, protocolUuid: str, duration: float = PROTOCOL_SEARCH_DURATION):
        """
            method used for search the new devices of a protocol, the search stops alone at the end of the duration
            (duration: in seconds)

                return:
                    bool (False if the protocol is unknown or not started, or if it can not search)
        """
        success = False
        protocol = self.search_protocol(protocolUuid)

        if protocol is not None:
            success = protocol.start_search(duration)

        return success

    def stop_search(self, protocolUuid: str):
        """
            method used for stop the search of a protocol before the end of its duration

                return:
                    bool (False if the protocol is unknown, if it does not search, or if its hardware still searches)
        """
        success = False
        protocol = self.search_protocol(protocolUuid)

        if protocol is not None:
            success = protocol.stop_search()

        return success

    def get_searching_protocols(self):
        """
            method used for get the protocols which search new devices now, in the order of the alphabet

                return:
                    list(Protocol)
        """
        return [protocol for protocol in self.get_protocols() if protocol.protocolIsSearching]

    def get_new_devices(self):
        """
            method used for get the devices found by all the protocols, which wait for the choice of the user

                return:
                    list(HomeAutomationDevice)
        """
        devices = []

        for protocol in self.get_protocols():
            devices = devices + protocol.get_new_devices()

        return devices

    def get_new_device_protocol(self, deviceUuid: str):
        """
            method used for get the protocol which found a new device

                return:
                    Protocol (None if no protocol found this device)
        """
        foundProtocol = None

        for protocol in self.get_protocols():
            if protocol.get_new_device(deviceUuid) is not None:
                foundProtocol = protocol
                break

        return foundProtocol

    def accept_new_device(self, deviceUuid: str, updateData: dict = None):
        """
            method used when the user wants a device found: it receives its name, its place... then it joins the devices

                return:
                    bool (False if the device is unknown, if a value is bad, or if the device can not be saved: it still waits)
        """
        success = False
        protocol = self.search_new_device_protocol(deviceUuid)

        if protocol is not None:
            success = protocol.accept_new_device(deviceUuid, updateData)

        return success

    def refuse_new_device(self, deviceUuid: str):
        """
            method used when the user does not want a device found: it is not given anymore until the next search

                return:
                    bool (False if the device is unknown)
        """
        success = False
        protocol = self.search_new_device_protocol(deviceUuid)

        if protocol is not None:
            success = protocol.refuse_new_device(deviceUuid)

        return success

    def search_new_device_protocol(self, deviceUuid: str):
        """
            method used by accept_new_device and refuse_new_device: a device not found is an event

                return:
                    Protocol (None if the manager is locked or if no protocol found this device)
        """
        protocol = None

        if self.readOnly == False:
            protocol = self.get_new_device_protocol(deviceUuid)

            if protocol is None:
                self.emit_protocol_event("notFound", None, "no protocol found this new device")

        return protocol

    """orders methods"""
    def treat_event(self, event: Event):
        """
            method used for give an event of the HomeAutomationDeviceManager to the protocols: a content asked is sent to its device
            (it only notes the order and ends immediately: it can be called by the on_event of the HomeAutomationDeviceManager)

                return:
                    bool (True if the event is an order and if its protocol will send it)
        """
        # imported here and not at the beginning of the file: the events import the classes of the devices
        from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequested import HomeAutomationDeviceValueRequested

        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(event, HomeAutomationDeviceValueRequested):
            deviceUuid = event.targetHomeAutomationDeviceUuid
            protocol = self.get_device_protocol(deviceUuid)

            if protocol is not None:
                self.add_order(protocol, deviceUuid, event.targetHomeAutomationDeviceValueKey)
                success = True
            else:
                extraData = {"homeAutomationDeviceUuid": deviceUuid, "homeAutomationDeviceName": event.targetHomeAutomationDeviceName}
                self.emit_protocol_event("notFound", None, "no protocol for this device", extraData)

        return success

    def add_order(self, protocol: Protocol, deviceUuid: str, key: str):
        """
            method used by treat_event for put an order after the other ones of its protocol
            (an order which already waits is not added: the protocol sends the last content asked)

                return:
                    None
        """
        with self._ordersLock:
            orders = self._waitingOrders.setdefault(protocol.uuid, [])

            if (deviceUuid, key) not in orders:
                orders.append((deviceUuid, key))

            if protocol.uuid not in self._orderThreads:
                # daemon: the program can end without waiting for the orders
                orderThread = threading.Thread(target=self.send_orders, args=(protocol,), daemon=True)
                self._orderThreads[protocol.uuid] = orderThread
                orderThread.start()

    def send_orders(self, protocol: Protocol):
        """
            method executed in the thread of a protocol: it sends its orders one after the other, and ends when there are no more
            (the result of each order is an event of the protocol: ProtocolValueSent or FailedSendProtocolValue)

                return:
                    None
        """
        order = self.take_order(protocol)

        while order is not None:
            try:
                protocol.send_value(order[0], order[1])
            except Exception as error:
                # error in a method written again by a mod: the next orders are sent
                self.write_log(f"order not sent: {type(error).__name__}", "ERROR")

            order = self.take_order(protocol)

    def take_order(self, protocol: Protocol):
        """
            method used by send_orders for take the next order of a protocol: without order, its thread is forgotten

                return:
                    tuple (uuid of the device, key of the value) (None if there is no order)
        """
        order = None

        with self._ordersLock:
            orders = self._waitingOrders.get(protocol.uuid, [])

            if orders != []:
                order = orders.pop(0)
            else:
                self._waitingOrders.pop(protocol.uuid, None)
                self._orderThreads.pop(protocol.uuid, None)

        return order

    def wait_orders(self, timeout: float = 10.0):
        """
            method used for wait until all the orders have left, for example before the end of the program
            (timeout: maximum duration in seconds)

                return:
                    bool (False if orders still wait)
        """
        # monotonic: clock which never goes back, even if the hour of the computer is changed
        limit = time.monotonic() + timeout

        for orderThread in list(self._orderThreads.copy().values()):
            # called by an event of the protocol: a thread can not wait for its own end
            if orderThread is not threading.current_thread():
                orderThread.join(max(0, limit - time.monotonic()))

        return self._orderThreads == {}

    """search methods"""
    def search_protocol(self, protocolUuid: str):
        """
            method used by the methods which use a protocol: a protocol not found is an event

                return:
                    Protocol (None if the manager is locked or if the protocol is unknown)
        """
        protocol = None

        if self.readOnly == False:
            protocol = self.get_protocol(protocolUuid)

            if protocol is None:
                self.emit_protocol_event("notFound")

        return protocol

    """storage methods"""
    def save_record(self, protocol: Protocol):
        """
            method used for write a protocol in the storage, without event

                return:
                    bool
        """
        success = False
        record = self.get_protocol_record(protocol)

        if record != {} and self.managerIsOpen:
            success = self._elementStorage.save_element(record)

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here and not at the beginning of the file: these events import the class Protocol)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.protocolEvents.protocolStorageEvents.protocolRegistered import ProtocolRegistered
        from classes.events.protocolEvents.protocolStorageEvents.protocolUnregistered import ProtocolUnregistered
        from classes.events.protocolEvents.protocolLifeCycleEvents.protocolUpdated import ProtocolUpdated
        from classes.events.protocolEvents.protocolStateEvents.protocolActivated import ProtocolActivated
        from classes.events.protocolEvents.protocolStateEvents.protocolDisabled import ProtocolDisabled
        from classes.events.errors.protocolErrors.protocolOperationErrors.protocolNotFound import ProtocolNotFound
        from classes.events.errors.protocolErrors.protocolOperationErrors.protocolAlreadyExists import ProtocolAlreadyExists
        from classes.events.errors.protocolErrors.protocolStorageErrors.failedLoadProtocol import FailedLoadProtocol
        from classes.events.errors.protocolErrors.protocolStorageErrors.failedRegisterProtocol import FailedRegisterProtocol
        from classes.events.errors.protocolErrors.protocolStorageErrors.failedUnregisterProtocol import FailedUnregisterProtocol
        from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedUpdateProtocol import FailedUpdateProtocol
        from classes.events.errors.protocolErrors.protocolStateErrors.failedActivateProtocol import FailedActivateProtocol
        from classes.events.errors.protocolErrors.protocolStateErrors.failedDisableProtocol import FailedDisableProtocol

        return {
            **HomeAutomationManager.get_event_classes(self),
            "registered": ProtocolRegistered,
            "unregistered": ProtocolUnregistered,
            "updated": ProtocolUpdated,
            "activated": ProtocolActivated,
            "disabled": ProtocolDisabled,
            "notFound": ProtocolNotFound,
            "alreadyExists": ProtocolAlreadyExists,
            "failedLoad": FailedLoadProtocol,
            "failedRegister": FailedRegisterProtocol,
            "failedUnregister": FailedUnregisterProtocol,
            "failedUpdate": FailedUpdateProtocol,
            "failedActivate": FailedActivateProtocol,
            "failedDisable": FailedDisableProtocol
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the protocol and of the device

                return:
                    str
        """
        text = event.event
        protocolName = getattr(event, "targetProtocolName", "")
        names = [protocolName, event.extraData.get("homeAutomationDeviceName", ""), event.extraData.get("homeAutomationDeviceValueKey", ""), event.subEvent]

        for name in names:
            if name != "":
                text = f"{text}: {name}"

        return text

    def emit_protocol_event(self, operation: str, protocol: Protocol = None, subEvent: str = "", extraData: dict = None):
        """
            method used for create an event about a protocol and emit it: it is written in the log and given to on_event
            (the events of the protocols themselves, like ProtocolStarted, are given to on_event too)

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, extraData=extraData, sourceName=self.sourceName, readOnly=False)

        if protocol is not None:
            event.set_target_from_instance(protocol)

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
                protocolsCount: {self.protocolsCount}\n\
                startedProtocolsCount: {self.startedProtocolsCount}\n")
        else:
            return NOT_CONFORM_TEXT
