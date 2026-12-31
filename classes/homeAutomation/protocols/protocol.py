"""extra import"""
import os
import threading

"""core imports"""
from globalValues import BASIC_LOG_LEVEL
from globalValues import MAX_LOG_SIZE
from globalValues import PROTOCOL_CONNECTION_LOST
from globalValues import PROTOCOL_STARTED
from globalValues import PROTOCOL_STARTING
from globalValues import PROTOCOL_STOPPED
from globalValues import PROTOCOL_STOPPING
from classes.mainClass import *
from classes.events.event import Event
from classes.events.errors.error import Error
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.homeAutomation.protocolDevices.protocolDevice import ProtocolDevice
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of protocol"
BASIC_CLASS_DESCRIPTION = "class mother of the protocols: Z-Wave, Zigbee, wifi... It makes the link between the real devices and the HomeAutomationDeviceManager"

class Protocol(MainClass):
    """
        class mother of the protocols: Z-Wave, Zigbee, wifi... It makes the link between the real devices and the HomeAutomationDeviceManager
            (a daughter only writes three methods: connect, disconnect and execute_send. It calls receive_value, receive_sign, lose_device and lose_connection when its hardware speaks)
            (a protocol is disabled by default: the user chooses the ones that he wants, see activate and disable)
            (the keys of the network and the addresses of the devices are never written in the events, in the log or in the text of the class)
            (there are no events for each protocol: the daughters use the ones of Protocol)

            example:
                class GardenProtocol(Protocol):    -> written by a mod
                    def connect(self):
                        self.radio = GardenRadio(onMessage=self.on_message)
                        return self.radio.open()

                    def disconnect(self):
                        self.radio.close()

                    def execute_send(self, device, key, content, address, partAddress=""):
                        return self.radio.send(address, key, content)

                    def on_message(self, address, key, content):    -> called by the radio
                        self.receive_value(address, key, content)

                protocol = GardenProtocol(protocolName="garden", readOnly=False)
                protocol.set_device_manager(manager)
                protocol.activate()
                protocol.start()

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

                protocolName: str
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

                protocol informations:
                    protocolName: name of the protocol, the same as the homeAutomationDeviceProtocolName of its devices, example: "zwave" (str)
                    protocolStatus: what the protocol does now: stopped, starting, started, stopping or connectionLost, never saved (str) (readonly)
                    protocolIsStarted: allow to know if the protocol is connected to its hardware (bool) (readonly)
                    protocolNeedsStart: allow to know if the protocol must be started again: its start failed or its connection is lost, and nobody stopped it, see ProtocolMonitor (bool) (readonly)
                    logFilePath: path of the log of the protocol, "" for no log (str)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the user wants this protocol, False by default: a disabled protocol does not start (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_protocol_name_conformity: method used for check if a value can be the name of the protocol, written again by a daughter which has only one name (return: bool ("" is accepted, but a protocol without name can not start))
                    get_protocol_device_class: method used for get the class which describes the devices of the protocol, written again by the daughters: ZwaveDevice for Z-Wave (return: class (ProtocolDevice, or one of its daughters))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Protocol)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Protocol)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Protocol)

                check methods:
                    check_protocolName_conformity: method used for check the protocolName attribute conformity (return: bool)
                    check_logFilePath_conformity: method used for check the logFilePath attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                methods written again by the daughters and the mods:
                    connect: work of the protocol at its start: open the USB key, the radio, the connection... Written again by each protocol (return: bool (True if the hardware is ready, False in the mother: it has no hardware))
                    disconnect: work of the protocol at its stop: close what connect opened. Written again by each protocol (return: None (an exception says that the hardware can not be closed))
                    execute_send: work of the protocol for send an order to a real device. Written again by each protocol (return: bool (True if the order is sent, False in the mother))
                    on_event: method called for each event and each error of the protocol: written again for react to them (warn the user, start again...) (return: None)

                activation methods:
                    disable: method used for disable the protocol: the user does not want it anymore, it is stopped before (return: bool (False if the class is locked, or if the protocol can not stop: it stays active))

                protocol manipulation methods:
                    set_device_manager: method used for give to the protocol the manager of the devices, it is never saved with the protocol (return: bool (False if the class is locked, if the protocol is not stopped, or if it is not a HomeAutomationDeviceManager))
                    get_device_manager: method used for get the manager of the devices used by the protocol (return: HomeAutomationDeviceManager (None if it is not given))
                    set_protocol_manager: method used by a ProtocolManager for receive the events of the protocol (None: nobody follows them anymore) (return: None)
                    get_start_refusal: method used for know why the protocol can not start now (return: str ("" if it can start))
                    start: method used for start the protocol: it opens its hardware, then its devices can speak (return: bool (False if the class is locked, if the protocol is disabled or already started, or if its hardware does not answer))
                    stop: method used for stop the protocol: its hardware is closed, and its devices do not answer anymore (return: bool (False if the class is locked, if the protocol is not started, or if its hardware can not be closed: stop can be called again))
                    close_connection: method used by start and stop for close the hardware: an exception of disconnect never stops the program (return: str ("" if the hardware is closed, the name of the exception if it is not))

                devices methods:
                    accepts_device: method used for know if a device belongs to the protocol, and if its address is possible with this protocol (return: bool)
                    get_devices: method used for get the devices of the protocol, in the order of the alphabet: a MultiDevice is only one device (return: list(HomeAutomationDevice) ([] if there is no manager))
                    get_device: method used for get a device from its address, or one of its parts (return: HomeAutomationDevice (None if the address or the part is unknown))

                sending methods:
                    send_value: method used for send to a device the content asked with the request_value of the manager (return: bool (False if the protocol is not started, if the device or the value is unknown, if nothing is asked, or if the order did not leave))
                    send_waiting_values: method used for send all the contents asked and not yet confirmed, for example after a start (return: bool (False if the protocol is not started, or if at least one order did not leave))

                receiving methods, called by the daughters when their hardware speaks:
                    is_listening: method used for know if the messages of the hardware are accepted: a device can speak before the end of the start (return: bool)
                    receive_value: method called when a device gives a content: the manager notes it and creates the events (light turned on, motion detected...) (return: bool (False if the protocol is stopped, if the device or the value is unknown, or if the content does not have the awaited type))
                    receive_sign: method called when a device gives a sign without content: it answers (return: bool (False if the protocol is stopped, or if the device is unknown))
                    lose_device: method called when a device does not answer anymore (return: bool (False if the protocol is stopped, or if the device is unknown))
                    lose_connection: method called when the hardware disappears: USB key removed, server stopped... All the devices do not answer anymore, start opens the hardware again (return: bool (False if the protocol is not started))
                    lose_devices: method used when the protocol does not hear its devices anymore: the manager then refuses the orders that nobody would receive (return: None)

                event methods:
                    get_event_classes: method used for get the classes of the events of the protocol: a daughter can add its own events (return: dict ({name of the operation: class of the event}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the device and the key of the value (return: str)
                    emit_event: method used for write an event in the log, then give it to on_event and to the ProtocolManager which has the protocol (return: bool (False if on_event failed))
                    emit_protocol_event: method used for create an event about the status of the protocol and emit it (return: bool (False if on_event failed))
                    emit_device_event: method used for create an event about an order and emit it: its extraData contains the device, the key and the content, except if the value is secret (return: bool (False if on_event failed))

                log methods:
                    write_log: method used for write a message in the log of the protocol (return: bool (False if the protocol has no log, or if the log can not be written))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, protocolName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "Protocol", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Protocol", isActive: bool = False, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_protocol_name_conformity(protocolName):
                if self.check_attribute_type_conformity(logFilePath, str):
                    self._protocolName = protocolName
                    self._logFilePath = logFilePath

                    # work of the protocol: never saved
                    self._protocolStatus = PROTOCOL_STOPPED
                    # the program or the user wants the protocol started, until the next stop
                    self._startIsAsked = False
                    self._deviceManager = None
                    self._protocolManager = None

                    # lock: only one thread at a time changes the status. It is never kept during a call to the manager or to the hardware:
                    # the manager has its own lock, two threads which wait for the lock of each other would never end
                    self._protocolLock = threading.RLock()
                    self._logLock = threading.RLock()
                else:
                    raise TypeError("logFilePath must be str")
            else:
                raise TypeError("protocolName must be the name of the protocol, a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_protocol_name_conformity(protocolName):
        """
            method used for check if a value can be the name of the protocol, written again by a daughter which has only one name

                return:
                    bool ("" is accepted, but a protocol without name can not start)
        """
        return protocolName == "" or HomeAutomationDeviceValue.check_name_conformity(protocolName)

    @staticmethod
    def get_protocol_device_class():
        """
            method used for get the class which describes the devices of the protocol, written again by the daughters: ZwaveDevice for Z-Wave

                return:
                    class (ProtocolDevice, or one of its daughters)
        """
        return ProtocolDevice

    ###Properties###
    @property
    def protocolName(self):
        return self._protocolName

    @protocolName.setter
    def protocolName(self, value):
        if self.readOnly == False:
            if self.check_protocol_name_conformity(value):
                self._protocolName = value
                self.update_update_informations()
            else:
                raise TypeError("protocolName must be the name of the protocol, a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolStatus(self):
        return self._protocolStatus

    @protocolStatus.setter
    def protocolStatus(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def protocolIsStarted(self):
        return self._protocolStatus == PROTOCOL_STARTED

    @protocolIsStarted.setter
    def protocolIsStarted(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def protocolNeedsStart(self):
        return self._startIsAsked and self.protocolStatus in (PROTOCOL_STOPPED, PROTOCOL_CONNECTION_LOST)

    @protocolNeedsStart.setter
    def protocolNeedsStart(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def logFilePath(self):
        return self._logFilePath

    @logFilePath.setter
    def logFilePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._logFilePath = value
                self.update_update_informations()
            else:
                raise TypeError("logFilePath must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_protocolName_conformity(self):
        """
            method used for check the protocolName attribute conformity

                return:
                    bool
        """
        protocolNameIsConform = False

        if self.check_protocol_name_conformity(self.protocolName):
            protocolNameIsConform = True

        return protocolNameIsConform

    def check_logFilePath_conformity(self):
        """
            method used for check the logFilePath attribute conformity

                return:
                    bool
        """
        logFilePathIsConform = False

        if self.check_attribute_type_conformity(self.logFilePath, str):
            logFilePathIsConform = True

        return logFilePathIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if self.check_protocolName_conformity() and self.check_logFilePath_conformity():
                attributesAreConform = True

        return attributesAreConform

    """methods written again by the daughters and the mods"""
    def connect(self):
        """
            work of the protocol at its start: open the USB key, the radio, the connection... Written again by each protocol
            (an exception is accepted: the protocol does not start and disconnect is called)

                return:
                    bool (True if the hardware is ready, False in the mother: it has no hardware)
        """
        return False

    def disconnect(self):
        """
            work of the protocol at its stop: close what connect opened. Written again by each protocol
            (it is called after a connect which failed too: a part of the hardware can be open)

                return:
                    None (an exception says that the hardware can not be closed)
        """
        pass

    def execute_send(self, device: HomeAutomationDevice, key: str, content, address: str, partAddress: str = ""):
        """
            work of the protocol for send an order to a real device. Written again by each protocol
            (the answer of the device comes after, with receive_value: this method only says if the order left)

                parameters:
                    device: device which receives the order, or the part of a MultiDevice (HomeAutomationDevice)
                    key: key of the value, example: "brightness" (str)
                    content: content asked, it can be secret: never write it in a log
                    address: address of the real device (str)
                    partAddress: number of the part in its device, "" if the device has no part: endpoint for Z-Wave (str)

                return:
                    bool (True if the order is sent, False in the mother)
        """
        return False

    def on_event(self, event: Event):
        """
            method called for each event and each error of the protocol: written again for react to them (warn the user, start again...)
            (it can be called by the thread of the hardware)

                return:
                    None
        """
        pass

    """activation methods"""
    def disable(self):
        """
            method used for disable the protocol: the user does not want it anymore, it is stopped before

                return:
                    bool (False if the class is locked, or if the protocol can not stop: it stays active)
        """
        success = False

        if self.readOnly == False:
            if (self.protocolStatus == PROTOCOL_STOPPED and self.protocolNeedsStart == False) or self.stop():
                success = MainClass.disable(self)

        return success

    """protocol manipulation methods"""
    def set_device_manager(self, deviceManager: HomeAutomationDeviceManager):
        """
            method used for give to the protocol the manager of the devices, it is never saved with the protocol

                return:
                    bool (False if the class is locked, if the protocol is not stopped, or if it is not a HomeAutomationDeviceManager)
        """
        success = False

        with self._protocolLock:
            if self.readOnly == False and self.protocolStatus == PROTOCOL_STOPPED:
                if self.check_attribute_type_conformity(deviceManager, HomeAutomationDeviceManager):
                    self._deviceManager = deviceManager
                    success = True

        return success

    def get_device_manager(self):
        """
            method used for get the manager of the devices used by the protocol

                return:
                    HomeAutomationDeviceManager (None if it is not given)
        """
        return self._deviceManager

    def set_protocol_manager(self, protocolManager=None):
        """
            method used by a ProtocolManager for receive the events of the protocol (None: nobody follows them anymore)

                return:
                    None
        """
        self._protocolManager = protocolManager

    def get_start_refusal(self):
        """
            method used for know why the protocol can not start now

                return:
                    str ("" if it can start)
        """
        refusal = ""

        if self.isActive == False:
            refusal = "protocol disabled"
        elif self.protocolName == "":
            refusal = "protocol without name"
        elif self._deviceManager is None:
            refusal = "no device manager"

        return refusal

    def start(self):
        """
            method used for start the protocol: it opens its hardware, then its devices can speak
            (after a lost connection, start opens the hardware again)

                return:
                    bool (False if the class is locked, if the protocol is disabled or already started, or if its hardware does not answer)
        """
        success = False
        isAllowed = False
        refusal = ""
        oldStatus = ""

        with self._protocolLock:
            if self.readOnly == False and self.protocolStatus in (PROTOCOL_STOPPED, PROTOCOL_CONNECTION_LOST):
                isAllowed = True
                oldStatus = self.protocolStatus
                refusal = self.get_start_refusal()

                if refusal == "":
                    self._protocolStatus = PROTOCOL_STARTING
                    self._startIsAsked = True

        if isAllowed and refusal == "":
            # what stays of the lost connection is closed: a USB key can not be opened twice
            if oldStatus == PROTOCOL_CONNECTION_LOST:
                self.close_connection()

            isConnected = False
            refusal = "no connection"

            try:
                isConnected = self.connect() == True
            except Exception as error:
                # the text of the error can contain an address or a secret: only its name is given
                refusal = type(error).__name__

            if isConnected == False:
                self.close_connection()

            with self._protocolLock:
                # the connection can already be lost by the thread of the hardware: its status stays
                if self.protocolStatus == PROTOCOL_STARTING:
                    if isConnected:
                        self._protocolStatus = PROTOCOL_STARTED
                        success = True
                    else:
                        self._protocolStatus = PROTOCOL_STOPPED
                elif isConnected:
                    refusal = "connection lost"

        if success:
            self.emit_protocol_event("started", oldStatus=oldStatus, newStatus=PROTOCOL_STARTED)
        elif isAllowed:
            self.emit_protocol_event("failedStart", refusal, oldStatus, self.protocolStatus)

        return success

    def stop(self):
        """
            method used for stop the protocol: its hardware is closed, and its devices do not answer anymore
            (if its last start failed, there is nothing to close: it is only not started again by the ProtocolMonitor)

                return:
                    bool (False if the class is locked, if the protocol is not started, or if its hardware can not be closed: stop can be called again)
        """
        success = False
        isAllowed = False
        oldStatus = ""

        with self._protocolLock:
            if self.readOnly == False and self.protocolStatus in (PROTOCOL_STARTED, PROTOCOL_CONNECTION_LOST):
                isAllowed = True
                oldStatus = self.protocolStatus
                self._protocolStatus = PROTOCOL_STOPPING
            elif self.readOnly == False and self.protocolNeedsStart:
                self._startIsAsked = False
                success = True

        if isAllowed:
            reason = self.close_connection()

            if reason == "":
                success = True
                self._startIsAsked = False
                self._protocolStatus = PROTOCOL_STOPPED
                self.lose_devices("protocol stopped")
                self.emit_protocol_event("stopped", oldStatus=oldStatus, newStatus=PROTOCOL_STOPPED)
            else:
                self._protocolStatus = oldStatus
                self.emit_protocol_event("failedStop", reason, oldStatus, oldStatus)

        return success

    def close_connection(self):
        """
            method used by start and stop for close the hardware: an exception of disconnect never stops the program

                return:
                    str ("" if the hardware is closed, the name of the exception if it is not)
        """
        reason = ""

        try:
            self.disconnect()
        except Exception as error:
            reason = type(error).__name__

        return reason

    """devices methods"""
    def accepts_device(self, device: HomeAutomationDevice):
        """
            method used for know if a device belongs to the protocol, and if its address is possible with this protocol

                return:
                    bool
        """
        isAccepted = False

        if self.check_attribute_type_conformity(device, HomeAutomationDevice) and self.protocolName != "":
            if device.homeAutomationDeviceProtocolName == self.protocolName and device.homeAutomationDeviceAddress != "":
                isAccepted = self.get_protocol_device_class().check_device_address_conformity(device.homeAutomationDeviceAddress)

        return isAccepted

    def get_devices(self):
        """
            method used for get the devices of the protocol, in the order of the alphabet: a MultiDevice is only one device

                return:
                    list(HomeAutomationDevice) ([] if there is no manager)
        """
        devices = []

        if self._deviceManager is not None:
            devices = [device for device in self._deviceManager.get_devices() if self.accepts_device(device)]

        return devices

    def get_device(self, address: str, partAddress: str = ""):
        """
            method used for get a device from its address, or one of its parts
            (partAddress: number of the part in the device, "" for the device itself)

                return:
                    HomeAutomationDevice (None if the address or the part is unknown)
        """
        foundDevice = None

        for device in self.get_devices():
            if device.homeAutomationDeviceAddress == address:
                if partAddress == "":
                    foundDevice = device
                elif isinstance(device, MultiDevice):
                    for part in device.multiDeviceParts:
                        if part.homeAutomationDeviceAddress == partAddress:
                            foundDevice = part
                            break
                break

        return foundDevice

    """sending methods"""
    def send_value(self, deviceUuid: str, key: str):
        """
            method used for send to a device the content asked with the request_value of the manager
            (the content is only confirmed when the device answers, see receive_value)

                return:
                    bool (False if the protocol is not started, if the device or the value is unknown, if nothing is asked, or if the order did not leave)
        """
        success = False
        device = None
        multiDevice = None
        value = None
        reason = ""

        if self.protocolIsStarted == False:
            reason = "protocol not started"
        else:
            device = self._deviceManager.get_device(deviceUuid)

            if device is not None:
                # a part: its number is its own address, the real address is the one of its device
                multiDevice = self._deviceManager.get_multi_device(deviceUuid)
                value = device.get_value(key)

            if device is None:
                reason = "device unknown"
            elif self.accepts_device(multiDevice if multiDevice is not None else device) == False:
                reason = "device refused by the protocol"
            elif self._deviceManager.is_device_active(device) == False:
                reason = "device disabled"
            elif value is None or value.is_waiting() == False:
                reason = "nothing to send"
            else:
                address = device.homeAutomationDeviceAddress
                partAddress = ""

                if multiDevice is not None:
                    address = multiDevice.homeAutomationDeviceAddress
                    partAddress = device.homeAutomationDeviceAddress

                reason = "order not sent"

                try:
                    success = self.execute_send(device, key, value.homeAutomationDeviceValueRequested, address, partAddress) == True
                except Exception as error:
                    # the text of the error can contain an address or a secret: only its name is given
                    reason = type(error).__name__

        if success:
            self.emit_device_event("valueSent", device, multiDevice, value)
        else:
            self.emit_device_event("failedSendValue", device, multiDevice, value, reason)

        return success

    def send_waiting_values(self):
        """
            method used for send all the contents asked and not yet confirmed, for example after a start
            (an order already sent whose answer is not come yet is sent again)

                return:
                    bool (False if the protocol is not started, or if at least one order did not leave)
        """
        success = False

        if self.protocolIsStarted:
            success = True

            for device in self._deviceManager.get_waiting_devices(self.protocolName):
                for value in device.get_waiting_values():
                    if self.send_value(device.uuid, value.homeAutomationDeviceValueKey) == False:
                        success = False

        return success

    """receiving methods, called by the daughters when their hardware speaks"""
    def is_listening(self):
        """
            method used for know if the messages of the hardware are accepted: a device can speak before the end of the start

                return:
                    bool
        """
        return self.protocolStatus in (PROTOCOL_STARTING, PROTOCOL_STARTED)

    def receive_value(self, address: str, key: str, content, partAddress: str = ""):
        """
            method called when a device gives a content: the manager notes it and creates the events (light turned on, motion detected...)

                example, the second relay of the device 12 is on:
                    self.receive_value("12", "on", True, "2")

                return:
                    bool (False if the protocol is stopped, if the device or the value is unknown, or if the content does not have the awaited type)
        """
        success = False

        if self.is_listening():
            device = self.get_device(address, partAddress)

            if device is not None:
                success = self._deviceManager.confirm_value(device.uuid, key, content)

        return success

    def receive_sign(self, address: str):
        """
            method called when a device gives a sign without content: it answers

                return:
                    bool (False if the protocol is stopped, or if the device is unknown)
        """
        success = False

        if self.is_listening():
            device = self.get_device(address)

            if device is not None:
                success = self._deviceManager.set_device_reachable(device.uuid)

        return success

    def lose_device(self, address: str):
        """
            method called when a device does not answer anymore

                return:
                    bool (False if the protocol is stopped, or if the device is unknown)
        """
        success = False

        if self.is_listening():
            device = self.get_device(address)

            if device is not None:
                success = self._deviceManager.set_device_unreachable(device.uuid, "no answer")

        return success

    def lose_connection(self, reason: str = ""):
        """
            method called when the hardware disappears: USB key removed, server stopped... All the devices do not answer anymore, start opens the hardware again
            (reason: short text written in the event, never an address)

                return:
                    bool (False if the protocol is not started)
        """
        success = False
        oldStatus = ""

        with self._protocolLock:
            if self.is_listening():
                oldStatus = self.protocolStatus
                self._protocolStatus = PROTOCOL_CONNECTION_LOST
                success = True

        if success:
            self.lose_devices("connection of the protocol lost")
            self.emit_protocol_event("connectionLost", reason, oldStatus, PROTOCOL_CONNECTION_LOST)

        return success

    def lose_devices(self, reason: str):
        """
            method used when the protocol does not hear its devices anymore: the manager then refuses the orders that nobody would receive

                return:
                    None
        """
        for device in self.get_devices():
            if device.homeAutomationDeviceIsReachable:
                self._deviceManager.set_device_unreachable(device.uuid, reason)

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the protocol: a daughter can add its own events
            (imported here and not at the beginning of the file: these events import the class Protocol)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.protocolEvents.protocolOperationEvents.protocolStarted import ProtocolStarted
        from classes.events.protocolEvents.protocolOperationEvents.protocolStopped import ProtocolStopped
        from classes.events.protocolEvents.protocolOperationEvents.protocolValueSent import ProtocolValueSent
        from classes.events.errors.protocolErrors.protocolOperationErrors.failedSendProtocolValue import FailedSendProtocolValue
        from classes.events.errors.protocolErrors.protocolOperationErrors.failedStartProtocol import FailedStartProtocol
        from classes.events.errors.protocolErrors.protocolOperationErrors.failedStopProtocol import FailedStopProtocol
        from classes.events.errors.protocolErrors.protocolOperationErrors.protocolConnectionLost import ProtocolConnectionLost

        return {
            "started": ProtocolStarted,
            "stopped": ProtocolStopped,
            "valueSent": ProtocolValueSent,
            "failedStart": FailedStartProtocol,
            "failedStop": FailedStopProtocol,
            "failedSendValue": FailedSendProtocolValue,
            "connectionLost": ProtocolConnectionLost
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the device and the key of the value

                return:
                    str
        """
        text = event.event

        if "homeAutomationDeviceName" in event.extraData:
            text = f"{text}: {event.extraData['homeAutomationDeviceName']}"

        if "homeAutomationDeviceValueKey" in event.extraData:
            text = f"{text} ({event.extraData['homeAutomationDeviceValueKey']})"

        if event.subEvent != "":
            text = f"{text}: {event.subEvent}"

        return text

    def emit_event(self, event: Event):
        """
            method used for write an event in the log, then give it to on_event and to the ProtocolManager which has the protocol
            (an error in the on_event of a mod never stops the protocol: it is only written in the log)

                return:
                    bool (False if on_event failed)
        """
        success = False
        level = BASIC_LOG_LEVEL
        if self.check_attribute_type_conformity(event, Error):
            level = "ERROR"

        self.write_log(self.get_event_text(event), level)

        try:
            self.on_event(event)
            success = True
        except Exception as error:
            # the text of the error can contain a secret: only its name is given
            self.write_log(f"on_event failed: {type(error).__name__}", "ERROR")

        # copy: the manager can be removed by another thread
        protocolManager = self._protocolManager

        if protocolManager is not None:
            protocolManager.emit_event(event)

        return success

    def emit_protocol_event(self, operation: str, subEvent: str = "", oldStatus: str = "", newStatus: str = ""):
        """
            method used for create an event about the status of the protocol and emit it
            (operation: key of get_event_classes, example: "started")

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, protocolAttributeName="protocolStatus", protocolOldValue=oldStatus, protocolNewValue=newStatus, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_instance(self)

        return self.emit_event(event)

    def emit_device_event(self, operation: str, device: HomeAutomationDevice = None, multiDevice: HomeAutomationDevice = None, value: HomeAutomationDeviceValue = None, subEvent: str = ""):
        """
            method used for create an event about an order and emit it: its extraData contains the device, the key and the content, except if the value is secret

                example of extraData:
                    {"homeAutomationDeviceUuid": "...", "homeAutomationDeviceName": "lamp", "homeAutomationDeviceValueKey": "on", "homeAutomationDeviceValueContent": True}

                return:
                    bool (False if on_event failed)
        """
        extraData = {}

        if device is not None:
            extraData["homeAutomationDeviceUuid"] = device.uuid
            extraData["homeAutomationDeviceName"] = device.homeAutomationDeviceName

        if multiDevice is not None:
            extraData["multiDeviceUuid"] = multiDevice.uuid
            extraData["multiDeviceName"] = multiDevice.homeAutomationDeviceName

        if value is not None:
            extraData["homeAutomationDeviceValueKey"] = value.homeAutomationDeviceValueKey

            if value.homeAutomationDeviceValueIsSecret == False:
                extraData["homeAutomationDeviceValueContent"] = value.homeAutomationDeviceValueRequested

        event = self.get_event_classes()[operation](subEvent=subEvent, extraData=extraData, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_instance(self)

        return self.emit_event(event)

    """log methods"""
    def write_log(self, message: str, level: str = BASIC_LOG_LEVEL):
        """
            method used for write a message in the log of the protocol
            (the folder of the log is created if it does not exist, and a log too big becomes an archive)

                return:
                    bool (False if the protocol has no log, or if the log can not be written)
        """
        success = False

        if self.logFilePath != "":
            with self._logLock:
                sourceName = self.protocolName

                if sourceName == "":
                    sourceName = self.className

                if LogFileTool.is_log_rotation_needed(self.logFilePath, MAX_LOG_SIZE):
                    LogFileTool.rotate_log_file(self.logFilePath)

                success = LogFileTool.append_log_entry(self.logFilePath, message, level, sourceName)

                if success == False:
                    if FolderTool.create_folder(os.path.dirname(self.logFilePath), createParents=True):
                        success = LogFileTool.append_log_entry(self.logFilePath, message, level, sourceName)

        return success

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
                    if key == "protocolName":
                        self.protocolName = updateData[key]
                        success = True

                    elif key == "logFilePath":
                        self.logFilePath = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the work of the protocol is not given: only its settings are saved)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'protocolName': self.protocolName,
                    'logFilePath': self.logFilePath
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad
            (a protocol loaded is always stopped)

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.protocolName = data['protocolName']
                    self.logFilePath = data['logFilePath']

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

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                protocolName: {self.protocolName}\n\
                protocolStatus: {self.protocolStatus}\n\
                logFilePath: {self.logFilePath}\n")
        else:
            return NOT_CONFORM_TEXT
