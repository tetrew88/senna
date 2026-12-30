"""core imports"""
from classes.homeAutomation.homeAutomationManagers.domicileManager import DomicileManager
from classes.monitors.monitor import *

"""basic values"""
BASIC_DESCRIPTION = "instance of domicile monitor"
BASIC_CLASS_DESCRIPTION = "class which watches the domiciles of a DomicileManager and signals their changes, even if another program made them"

class DomicileMonitor(Monitor):
    """
        class which watches the domiciles of a DomicileManager and signals their changes, even if another program made them
        (it only signals: it never changes a domicile)

            example:
                class MyMonitor(DomicileMonitor):
                    def on_event(self, event):
                        if isinstance(event, DomicileStatusChanged):
                            print(event.targetDomicileName, event.domicileOldValue, event.domicileNewValue)

                monitor = MyMonitor(monitorName="domiciles", readOnly=False)
                monitor.set_domicile_manager(manager)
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

                monitor work informations (never saved: a monitor loaded from a dict is not started and has no manager):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorDomicileCount: number of domiciles, seen at the last check (int) (readonly)
                    monitorPlaceCount: number of places (rooms and exteriors) of these domiciles (int) (readonly)
                    domicileManager: manager of the watched domiciles, see set_domicile_manager (DomicileManager (None: nothing is watched)) (readonly)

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

            limits:
                - the first check only learns the domiciles: what existed before is not signaled
                - a value changed two times between two checks gives only one event: on_event of the DomicileManager receives the two
                - the on_event of the DomicileManager must not call the monitor: each one could wait for the other without end

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: DomicileMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: DomicileMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: DomicileMonitor)

                set methods:
                    set_domicile_manager: method used for give the manager of the domiciles to watch, the monitor only reads them (return: bool (False if the monitor is locked, or if the value is not a manager))
                    forget_checks: method used for forget the previous checks: the next one learns the domiciles again, without signal them (return: None)

                get methods:
                    get_watched_domiciles: method used for get the domiciles seen at the last check (return: list(Domicile))

                domicile check methods:
                    execute_check: work of the monitor, called at each check: it reads the domiciles, then signals what changed since the last check (return: bool (True if all is good, False if a domicile is damaged, if the domiciles can not be read or if the monitor has no manager))
                    signal_domiciles_changes: method used by execute_check for signal the new domiciles, the changed ones and the removed ones (return: None)
                    signal_damaged_domiciles: method used by execute_check for signal one time each domicile which can not be read any more (return: None)

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict ({name of the operation: class of the event}))
                    get_event_text: method used for get the text of an event written in the log, with the names of the domicile and of the place (return: str)
    """

    def __init__(self, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "DomicileMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "DomicileMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # manager of the watched domiciles: never saved
            self._domicileManager = None

            self.forget_checks()

        except Exception as error:
            raise error

    ###Properties###
    @property
    def domicileManager(self):
        return self._domicileManager

    @domicileManager.setter
    def domicileManager(self, value):
        raise PermissionError("readOnly attribute, see set_domicile_manager")

    @property
    def monitorDomicileCount(self):
        return len(self.get_watched_domiciles())

    @monitorDomicileCount.setter
    def monitorDomicileCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorPlaceCount(self):
        return sum(domicile.domicilePlacesCount for domicile in self.get_watched_domiciles())

    @monitorPlaceCount.setter
    def monitorPlaceCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """set methods"""
    def set_domicile_manager(self, domicileManager: DomicileManager):
        """
            method used for give the manager of the domiciles to watch, the monitor only reads them

                return:
                    bool (False if the monitor is locked, or if the value is not a manager)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(domicileManager, DomicileManager):
            with self._monitorLock:
                self._domicileManager = domicileManager
                # the domiciles of the previous manager are forgotten
                self.forget_checks()
                success = True

        return success

    def forget_checks(self):
        """
            method used for forget the previous checks: the next one learns the domiciles again, without signal them

                return:
                    None
        """
        # domiciles of the last check, None: never read. {domicileId: Domicile}
        self._watchedDomiciles = None

        # uuid of the damaged domiciles already signaled
        self._signaledDamagedUuids = []

        # allow to signal only one time that the domiciles can not be read
        self._domicilesAreAvailable = True

    """get methods"""
    def get_watched_domiciles(self):
        """
            method used for get the domiciles seen at the last check

                return:
                    list(Domicile)
        """
        return list((self._watchedDomiciles or {}).values())

    """domicile check methods"""
    def execute_check(self):
        """
            work of the monitor, called at each check: it reads the domiciles, then signals what changed since the last check

                return:
                    bool (True if all is good, False if a domicile is damaged, if the domiciles can not be read or if the monitor has no manager)
        """
        success = False
        result = None

        with self._monitorLock:
            if self.domicileManager is not None:
                result = self.domicileManager.read_domiciles()

                if result is not None:
                    self.signal_domiciles_changes(result["domiciles"], result["damagedUuids"])
                    self.signal_damaged_domiciles(result["damagedUuids"])
                    success = result["damagedUuids"] == []
                elif self._domicilesAreAvailable:
                    self.emit_monitor_event("failedCheck", "domiciles not available")

                self._domicilesAreAvailable = result is not None

        return success

    def signal_domiciles_changes(self, domiciles: list, damagedUuids: list):
        """
            method used by execute_check for signal the new domiciles, the changed ones and the removed ones

                return:
                    None
        """
        oldDomiciles = self._watchedDomiciles
        newDomiciles = {domicile.domicileId: domicile for domicile in domiciles}
        events = []

        # None: first check, it only learns
        if oldDomiciles is not None:
            for domicileId, domicile in newDomiciles.items():
                events = events + self.domicileManager.create_domicile_events(oldDomiciles.get(domicileId), domicile)

            for domicileId, domicile in oldDomiciles.items():
                # a damaged domicile is not a removed one: its last known state is kept
                if domicileId in damagedUuids:
                    newDomiciles[domicileId] = domicile
                elif domicileId not in newDomiciles:
                    events = events + self.domicileManager.create_domicile_events(domicile, None)

        # before the events: on_event can use get_watched_domiciles
        self._watchedDomiciles = newDomiciles

        for event in events:
            self.emit_event(event)

    def signal_damaged_domiciles(self, damagedUuids: list):
        """
            method used by execute_check for signal one time each domicile which can not be read any more

                return:
                    None
        """
        signaledUuids = self._signaledDamagedUuids
        self._signaledDamagedUuids = damagedUuids

        for domicileUuid in damagedUuids:
            if domicileUuid not in signaledUuids:
                self.emit_event(self.domicileManager.create_domicile_event("failedLoad", self._watchedDomiciles.get(domicileUuid), "domicile damaged", None, domicileUuid))

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class DomicileMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorStarted import DomicileMonitorStarted
        from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorStopped import DomicileMonitorStopped
        from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedStartDomicileMonitor import FailedStartDomicileMonitor
        from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedStopDomicileMonitor import FailedStopDomicileMonitor
        from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedCheckDomiciles import FailedCheckDomiciles

        return {
            "started": DomicileMonitorStarted,
            "stopped": DomicileMonitorStopped,
            "failedStart": FailedStartDomicileMonitor,
            "failedStop": FailedStopDomicileMonitor,
            "failedCheck": FailedCheckDomiciles
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the names of the domicile and of the place

                return:
                    str
        """
        names = [getattr(event, name, "") for name in ["targetDomicileName", "targetPlaceName", "domicilePlaceName"]]

        return ": ".join(text for text in [event.event, *names, event.subEvent] if text != "")

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{Monitor.__str__(self)}\
                monitorDomicileCount: {self.monitorDomicileCount}\n\
                monitorPlaceCount: {self.monitorPlaceCount}\n")
        else:
            return NOT_CONFORM_TEXT