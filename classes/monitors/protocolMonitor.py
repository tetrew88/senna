"""extra import"""
import time

"""core imports"""
from globalValues import PROTOCOL_ALERT_ATTEMPTS
from globalValues import PROTOCOL_MAX_RETRY_INTERVAL
from globalValues import PROTOCOL_RETRY_INTERVAL
from classes.homeAutomation.homeAutomationManagers.protocolManager import ProtocolManager
from classes.homeAutomation.protocols.protocol import Protocol
from classes.monitors.monitor import *

"""basic values"""
BASIC_DESCRIPTION = "instance of protocol monitor"
BASIC_CLASS_DESCRIPTION = "class which watches the protocols of a ProtocolManager and starts again the ones whose start failed or whose connection is lost"

class ProtocolMonitor(Monitor):
    """
        class which watches the protocols of a ProtocolManager and starts again the ones whose start failed or whose connection is lost
            (USB key removed then plugged again, server of the protocol started after the program...)
            (it never starts a disabled protocol, or a protocol stopped by the user: only the ones which wait for their hardware)

            example:
                class MyMonitor(ProtocolMonitor):
                    def on_event(self, event):
                        if isinstance(event, FailedReconnectProtocol):
                            print(event.targetProtocolName, "does not find its hardware")

                        elif isinstance(event, ProtocolReconnected):
                            print(event.targetProtocolName, "works again")

                monitor = MyMonitor(monitorName="protocols", logFilePath="logs/protocols.log", readOnly=False)
                monitor.set_protocol_manager(protocolManager)
                monitor.start()

            heritage:
                MainClass
                Monitor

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

                monitorName: str
                monitorInterval: int or float (in seconds)
                logFilePath: str

                protocolRetryInterval: int or float (in seconds)
                protocolMaxRetryInterval: int or float (in seconds)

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

                monitor informations:
                    monitorName: name of the monitor, written in its log (str)
                    monitorInterval: duration between two checks, in seconds (float)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    protocolRetryInterval: duration before the second try for start again a protocol, in seconds: it is doubled after each failure (float)
                    protocolMaxRetryInterval: longest duration between two tries, in seconds (float)

                monitor work informations (never saved: a monitor loaded from a dict is not started and has no manager):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorProtocolCount: number of protocols wanted by the user, seen at the last check (int) (readonly)
                    monitorStartedProtocolCount: number of these protocols connected to their hardware, seen at the last check (int) (readonly)
                    protocolManager: manager of the watched protocols, see set_protocol_manager (ProtocolManager (None: nothing is watched)) (readonly)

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

            events of a protocol:
                ProtocolReconnected: the protocol waited for its hardware, and works again
                FailedReconnectProtocol: several tries failed, the hardware does not come back, signaled only one time until the protocol starts again

            limits:
                - a protocol must call lose_connection when its hardware disappears: the monitor can not know it alone
                - the protocols are started one after the other: a hardware which needs time for answer delays the next ones
                - the alert FailedReconnectProtocol is given one time, after several failed tries: a USB key plugged again quickly is not signaled

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProtocolMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProtocolMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProtocolMonitor)

                check methods:
                    check_protocolRetryInterval_conformity: method used for check the protocolRetryInterval attribute conformity (return: bool)
                    check_protocolMaxRetryInterval_conformity: method used for check the protocolMaxRetryInterval attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                set methods:
                    set_protocol_manager: method used for give the manager of the protocols to watch (return: bool (False if the monitor is locked, or if the value is not a manager))
                    forget_checks: method used for forget the previous checks and the failed tries (return: None)

                protocol check methods:
                    execute_check: work of the monitor, called at each check: it starts again the protocols which wait for their hardware, when it is the moment for a new try (return: bool (True if all is good, False if a protocol still waits for its hardware or if the monitor has no manager))
                    try_to_start: method used by execute_check for start again a protocol, if it is the moment for a new try (return: bool (True if the protocol is started))
                    get_retry_delay: method used for get the duration before the next try, a mod can write it again: 10, 20, 40... seconds, until protocolMaxRetryInterval (return: float (in seconds))

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict ({name of the operation: class of the event}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the protocol (return: str)
                    emit_protocol_event: method used for create an event about a protocol and emit it: its extraData contains the number of tries and the duration of the wait (return: bool (False if on_event failed))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", protocolRetryInterval: float = PROTOCOL_RETRY_INTERVAL, protocolMaxRetryInterval: float = PROTOCOL_MAX_RETRY_INTERVAL, id: int = 0, readOnly: bool = True, classType: str = "ProtocolMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProtocolMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Monitor.__init__(self,
                             monitorName=monitorName,
                             monitorInterval=monitorInterval,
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

            if self.check_duration_conformity(protocolRetryInterval):
                if self.check_duration_conformity(protocolMaxRetryInterval):
                    self._protocolRetryInterval = float(protocolRetryInterval)
                    self._protocolMaxRetryInterval = float(protocolMaxRetryInterval)

                    # manager of the watched protocols: never saved
                    self._protocolManager = None

                    self.forget_checks()
                else:
                    raise TypeError("protocolMaxRetryInterval must be a number of seconds, more than 0")
            else:
                raise TypeError("protocolRetryInterval must be a number of seconds, more than 0")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def protocolRetryInterval(self):
        return self._protocolRetryInterval

    @protocolRetryInterval.setter
    def protocolRetryInterval(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._protocolRetryInterval = float(value)
                self.update_update_informations()
            else:
                raise TypeError("protocolRetryInterval must be a number of seconds, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolMaxRetryInterval(self):
        return self._protocolMaxRetryInterval

    @protocolMaxRetryInterval.setter
    def protocolMaxRetryInterval(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._protocolMaxRetryInterval = float(value)
                self.update_update_informations()
            else:
                raise TypeError("protocolMaxRetryInterval must be a number of seconds, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def protocolManager(self):
        return self._protocolManager

    @protocolManager.setter
    def protocolManager(self, value):
        raise PermissionError("readOnly attribute, see set_protocol_manager")

    @property
    def monitorProtocolCount(self):
        return self._protocolCount

    @monitorProtocolCount.setter
    def monitorProtocolCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorStartedProtocolCount(self):
        return self._startedProtocolCount

    @monitorStartedProtocolCount.setter
    def monitorStartedProtocolCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_protocolRetryInterval_conformity(self):
        """
            method used for check the protocolRetryInterval attribute conformity

                return:
                    bool
        """
        protocolRetryIntervalIsConform = False

        if self.check_attribute_type_conformity(self.protocolRetryInterval, float) and self.check_duration_conformity(self.protocolRetryInterval):
            protocolRetryIntervalIsConform = True

        return protocolRetryIntervalIsConform

    def check_protocolMaxRetryInterval_conformity(self):
        """
            method used for check the protocolMaxRetryInterval attribute conformity

                return:
                    bool
        """
        protocolMaxRetryIntervalIsConform = False

        if self.check_attribute_type_conformity(self.protocolMaxRetryInterval, float) and self.check_duration_conformity(self.protocolMaxRetryInterval):
            protocolMaxRetryIntervalIsConform = True

        return protocolMaxRetryIntervalIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Monitor.check_attributes_conformity(self):
            if self.check_protocolRetryInterval_conformity() and self.check_protocolMaxRetryInterval_conformity():
                attributesAreConform = True

        return attributesAreConform

    """set methods"""
    def set_protocol_manager(self, protocolManager: ProtocolManager):
        """
            method used for give the manager of the protocols to watch

                return:
                    bool (False if the monitor is locked, or if the value is not a manager)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(protocolManager, ProtocolManager):
            with self._monitorLock:
                self._protocolManager = protocolManager
                # the protocols of the previous manager are forgotten
                self.forget_checks()
                success = True

        return success

    def forget_checks(self):
        """
            method used for forget the previous checks and the failed tries

                return:
                    None
        """
        # protocols which wait for their hardware: {uuid of the protocol: {"attemptsCount": int, "startTime": float, "nextAttemptTime": float}}
        self._waitingProtocols = {}

        self._protocolCount = 0
        self._startedProtocolCount = 0

    """protocol check methods"""
    def execute_check(self):
        """
            work of the monitor, called at each check: it starts again the protocols which wait for their hardware, when it is the moment for a new try

                return:
                    bool (True if all is good, False if a protocol still waits for its hardware or if the monitor has no manager)
        """
        success = False

        if self.protocolManager is not None:
            protocols = self.protocolManager.get_active_protocols()

            # protocol removed, disabled, stopped by the user or started by the program: its tries are forgotten
            neededUuids = [protocol.uuid for protocol in protocols if protocol.protocolNeedsStart]
            self._waitingProtocols = {uuid: waiting for uuid, waiting in self._waitingProtocols.items() if uuid in neededUuids}

            for protocol in protocols:
                # read again: the user can stop a protocol while the monitor starts another one
                if protocol.uuid in neededUuids and protocol.isActive and protocol.protocolNeedsStart:
                    self.try_to_start(protocol)

            self._protocolCount = len(protocols)
            self._startedProtocolCount = len([protocol for protocol in protocols if protocol.protocolIsStarted])
            success = self._waitingProtocols == {}

        return success

    def try_to_start(self, protocol: Protocol):
        """
            method used by execute_check for start again a protocol, if it is the moment for a new try
            (the protocol creates its own events too: ProtocolStarted or FailedStartProtocol, given to the ProtocolManager)

                return:
                    bool (True if the protocol is started)
        """
        success = False
        # monotonic: clock which never goes back, even if the hour of the computer is changed
        currentTime = time.monotonic()
        waiting = self._waitingProtocols.setdefault(protocol.uuid, {"attemptsCount": 0, "startTime": currentTime, "nextAttemptTime": currentTime})

        if currentTime >= waiting["nextAttemptTime"]:
            waiting["attemptsCount"] += 1
            success = self.protocolManager.start_protocol(protocol.uuid)

            if success:
                del self._waitingProtocols[protocol.uuid]
                self.emit_protocol_event("reconnected", protocol, waiting)
            else:
                # the duration is counted from the end of the try: a hardware can need time for not answer
                waiting["nextAttemptTime"] = time.monotonic() + self.get_retry_delay(protocol, waiting["attemptsCount"])

                # only one alert, until the protocol starts again
                if waiting["attemptsCount"] == PROTOCOL_ALERT_ATTEMPTS:
                    self.emit_protocol_event("failedReconnect", protocol, waiting)

        return success

    def get_retry_delay(self, protocol: Protocol, attemptsCount: int):
        """
            method used for get the duration before the next try, a mod can write it again: 10, 20, 40... seconds, until protocolMaxRetryInterval

                return:
                    float (in seconds)
        """
        delay = self.protocolRetryInterval

        for number in range(attemptsCount - 1):
            if delay < self.protocolMaxRetryInterval:
                delay = delay * 2

        return min(delay, self.protocolMaxRetryInterval)

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class ProtocolMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorOperationEvents.protocolMonitorStarted import ProtocolMonitorStarted
        from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorOperationEvents.protocolMonitorStopped import ProtocolMonitorStopped
        from classes.events.protocolEvents.protocolOperationEvents.protocolReconnected import ProtocolReconnected
        from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedStartProtocolMonitor import FailedStartProtocolMonitor
        from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedStopProtocolMonitor import FailedStopProtocolMonitor
        from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedCheckProtocols import FailedCheckProtocols
        from classes.events.errors.protocolErrors.protocolOperationErrors.failedReconnectProtocol import FailedReconnectProtocol

        return {
            "started": ProtocolMonitorStarted,
            "stopped": ProtocolMonitorStopped,
            "failedStart": FailedStartProtocolMonitor,
            "failedStop": FailedStopProtocolMonitor,
            "failedCheck": FailedCheckProtocols,
            "reconnected": ProtocolReconnected,
            "failedReconnect": FailedReconnectProtocol
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the protocol

                return:
                    str
        """
        text = Monitor.get_event_text(self, event)
        protocolName = getattr(event, "targetProtocolName", "")

        if protocolName != "":
            text = f"{text}: {protocolName}"

        return text

    def emit_protocol_event(self, operation: str, protocol: Protocol, waiting: dict):
        """
            method used for create an event about a protocol and emit it: its extraData contains the number of tries and the duration of the wait

                example of extraData:
                    {"attemptsCount": 3, "waitDuration": 30.2}

                return:
                    bool (False if on_event failed)
        """
        extraData = {"attemptsCount": waiting["attemptsCount"], "waitDuration": round(time.monotonic() - waiting["startTime"], 1)}
        event = self.get_event_classes()[operation](extraData=extraData, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_instance(protocol)

        return self.emit_event(event)

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new values are used from the next check, without stopping the monitor)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "protocolRetryInterval":
                        self.protocolRetryInterval = updateData[key]
                        success = True

                    elif key == "protocolMaxRetryInterval":
                        self.protocolMaxRetryInterval = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if Monitor.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the work of the monitor is not given: only its settings are saved)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = Monitor.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'protocolRetryInterval': self.protocolRetryInterval,
                    'protocolMaxRetryInterval': self.protocolMaxRetryInterval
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
                    self.protocolRetryInterval = data['protocolRetryInterval']
                    self.protocolMaxRetryInterval = data['protocolMaxRetryInterval']

                    if Monitor.from_dict(self, data):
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
            return (f"{Monitor.__str__(self)}\
                protocolRetryInterval: {self.protocolRetryInterval}\n\
                protocolMaxRetryInterval: {self.protocolMaxRetryInterval}\n\
                monitorProtocolCount: {self.monitorProtocolCount}\n\
                monitorStartedProtocolCount: {self.monitorStartedProtocolCount}\n")
        else:
            return NOT_CONFORM_TEXT
