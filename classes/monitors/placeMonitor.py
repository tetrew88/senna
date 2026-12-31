"""extra import"""
import copy

"""core imports"""
from globalValues import MEASURE_SENSOR_STEPS
from classes.homeAutomation.domiciles.places.place import Place
from classes.homeAutomation.homeAutomationManagers.domicileManager import DomicileManager
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.monitors.monitor import *
from classes.tools.homeAutomationTools.domicileTool import DomicileTool
from classes.tools.homeAutomationTools.placeTool import PlaceTool
from classes.events.placeEvents.placeOperationEvents.placeOperationEvent import PlaceOperationEvent
from classes.events.placeEvents.placeOperationEvents.placeDetectionEnded import PlaceDetectionEnded
from classes.events.placeEvents.placeOperationEvents.placeDetectionLost import PlaceDetectionLost
from classes.events.placeEvents.placeOperationEvents.placeDetectionStarted import PlaceDetectionStarted
from classes.events.placeEvents.placeOperationEvents.placeMeasureChanged import PlaceMeasureChanged
from classes.events.placeEvents.placeOperationEvents.placeMeasureLost import PlaceMeasureLost

"""basic values"""
BASIC_DESCRIPTION = "instance of place monitor"
BASIC_CLASS_DESCRIPTION = "class which watches the rooms and the exteriors and signals the changes of their temperature, of their humidity, of their detections..."

class PlaceMonitor(Monitor):
    """
        class which watches the rooms and the exteriors and signals the changes of their temperature, of their humidity, of their detections...
        (it only signals: the values are calculated from the sensors by PlaceTool, and never written in the places)

            example:
                class MyMonitor(PlaceMonitor):
                    def on_event(self, event):
                        if isinstance(event, PlaceMeasureChanged) and event.placeAttributeName == MEASURE_SENSOR_TEMPERATURE:
                            print(event.targetPlaceName, event.placeOldValue, event.placeNewValue, event.extraData["unit"])

                monitor = MyMonitor(monitorName="places", readOnly=False)
                monitor.set_domicile_manager(domicileManager)
                monitor.set_device_manager(deviceManager)
                monitor.start()

                in the on_event of the device manager, for not wait for the next check:
                    monitor.request_check()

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
                    monitorSensorCount: number of sensors in the watched places (the silent ones too), seen at the last check (int) (readonly)
                    monitorPlaceCount: number of watched places (rooms and exteriors), seen at the last check (int) (readonly)
                    domicileManager: manager of the domiciles whose places are watched, see set_domicile_manager (DomicileManager (None: nothing is watched)) (readonly)
                    deviceManager: manager of the sensors, see set_device_manager (HomeAutomationDeviceManager (None: nothing is watched)) (readonly)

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
                - the first check of a place only learns: what existed before is not signaled
                - a detection shorter than the interval between two checks can be missed: call request_check, or use the events of the HomeAutomationDeviceManager
                - the on_event of the managers must not call check: each one could wait for the other without end. request_check never waits

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PlaceMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PlaceMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PlaceMonitor)

                set methods:
                    set_domicile_manager: method used for give the manager of the domiciles whose places are watched, the monitor only reads them (return: bool (False if the monitor is locked, or if the value is not a manager))
                    set_device_manager: method used for give the manager of the sensors, the monitor only reads them (return: bool (False if the monitor is locked, or if the value is not a manager))
                    forget_checks: method used for forget the previous checks: the next one learns the places again, without signal them (return: None)

                get methods:
                    get_watched_places: method used for get the places seen at the last check (return: list(Place))
                    get_place_measures: method used for get the measures of a place at the last check (return: dict (see PlaceTool.get_place_measures, {} if the place is not watched))
                    get_place_detections: method used for get the detections of a place at the last check (return: dict (see PlaceTool.get_place_detections, {} if the place is not watched))
                    get_measure_step: method used for get the change of a measure which deserves an event, written again by a mod (return: int or float (0: each change))

                monitor manipulation methods:
                    request_check: method used for ask a check now to the started monitor, without waiting for it (return: bool (False if the monitor is not started))
                    run_checks: method executed in the background by start: it does the checks until the stop (return: None)
                    stop: method used for stop the monitor: the check in progress is finished before (return: bool)

                place check methods:
                    execute_check: work of the monitor, called at each check: it reads the places, then signals what changed since the last check (return: bool (True if all is good, False if the places can not be read, if a place can not be checked or if a manager is missing))
                    read_places: method used by execute_check for update the list of the watched places (return: bool (False if they can not be read: the last known ones are kept))
                    check_place: method used by execute_check for calculate the values of a place, then signal the changes (return: None)
                    signal_measures: method used by check_place for signal the measures which changed and the ones which are unknown now (return: None)
                    signal_detections: method used by check_place for signal the detections which start, which end and the ones which are unknown now (return: None)

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict ({name of the operation: class of the event}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the place and its new value (return: str)
                    emit_place_event: method used for create an event about a place and emit it (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "PlaceMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PlaceMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # managers of the places and of the sensors: never saved
            self._domicileManager = None
            self._deviceManager = None

            # allow to wake up the monitor before the end of its interval
            self._checkRequest = threading.Event()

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
    def deviceManager(self):
        return self._deviceManager

    @deviceManager.setter
    def deviceManager(self, value):
        raise PermissionError("readOnly attribute, see set_device_manager")

    @property
    def monitorSensorCount(self):
        return sum(watched["sensorsCount"] for watched in self._watchedPlaces.copy().values())

    @monitorSensorCount.setter
    def monitorSensorCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorPlaceCount(self):
        return len(self._watchedPlaces)

    @monitorPlaceCount.setter
    def monitorPlaceCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """set methods"""
    def set_domicile_manager(self, domicileManager: DomicileManager):
        """
            method used for give the manager of the domiciles whose places are watched, the monitor only reads them

                return:
                    bool (False if the monitor is locked, or if the value is not a manager)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(domicileManager, DomicileManager):
            with self._monitorLock:
                self._domicileManager = domicileManager
                # the places of the previous manager are forgotten
                self.forget_checks()
                success = True

        return success

    def set_device_manager(self, deviceManager: HomeAutomationDeviceManager):
        """
            method used for give the manager of the sensors, the monitor only reads them

                return:
                    bool (False if the monitor is locked, or if the value is not a manager)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(deviceManager, HomeAutomationDeviceManager):
            with self._monitorLock:
                self._deviceManager = deviceManager
                # the values of the previous sensors are forgotten
                self.forget_checks()
                success = True

        return success

    def forget_checks(self):
        """
            method used for forget the previous checks: the next one learns the places again, without signal them

                return:
                    None
        """
        # {placeId: {"place", "sensorsCount", "measures", "detections", "signaledMeasures", "signaledDetections"}}
        #   measures and detections: result of the last check, None: the place was never checked
        #   signaledMeasures: {type: {"value", "unit"}}, signaledDetections: {type: bool}, last values signaled, value None: lost
        self._watchedPlaces = {}

        # allow to signal only one time that the places can not be read
        self._placesAreAvailable = True

    """get methods"""
    def get_watched_places(self):
        """
            method used for get the places seen at the last check

                return:
                    list(Place)
        """
        # copy: the monitor can check the places at the same time
        return [watched["place"] for watched in self._watchedPlaces.copy().values()]

    def get_place_measures(self, placeId: str):
        """
            method used for get the measures of a place at the last check
            (for the values of now: HomeAutomationDeviceManager.get_place_measures)

                return:
                    dict (see PlaceTool.get_place_measures, {} if the place is not watched)
        """
        return copy.deepcopy(self._watchedPlaces.get(placeId, {}).get("measures") or {})

    def get_place_detections(self, placeId: str):
        """
            method used for get the detections of a place at the last check
            (for the values of now: HomeAutomationDeviceManager.get_place_detections)

                return:
                    dict (see PlaceTool.get_place_detections, {} if the place is not watched)
        """
        return copy.deepcopy(self._watchedPlaces.get(placeId, {}).get("detections") or {})

    def get_measure_step(self, place: Place, measureType: str):
        """
            method used for get the change of a measure which deserves an event, written again by a mod
            (the change is counted since the last event: a slow change is signaled too)

                return:
                    int or float (0: each change)
        """
        return MEASURE_SENSOR_STEPS.get(measureType, 0)

    """monitor manipulation methods"""
    def request_check(self):
        """
            method used for ask a check now to the started monitor, without waiting for it: it can be called by the on_event of a manager

                return:
                    bool (False if the monitor is not started)
        """
        success = False

        if self.monitorIsRunning:
            self._checkRequest.set()
            success = True

        return success

    def run_checks(self, stopRequest: threading.Event):
        """
            method executed in the background by start: it does the checks until the stop

                return:
                    None
        """
        while stopRequest.is_set() == False:
            # before the check: a request made during the check gives another check
            self._checkRequest.clear()
            self.check()

            # the wait ends immediately if a check or the stop is asked
            if stopRequest.is_set() == False:
                self._checkRequest.wait(self.monitorInterval)

    def stop(self, timeout: float = MONITOR_STOP_TIMEOUT):
        """
            method used for stop the monitor: the check in progress is finished before
            (timeout: maximum duration in seconds given to the check in progress)

                return:
                    bool (True if the monitor is stopped, False if it is locked, not started, or if the check in progress is too long)
        """
        if self.readOnly == False and self.monitorIsRunning and self.check_duration_conformity(timeout):
            # in this order: the monitor wakes up, then sees that the stop is asked
            self._stopRequest.set()
            self._checkRequest.set()

        return Monitor.stop(self, timeout)

    """place check methods"""
    def execute_check(self):
        """
            work of the monitor, called at each check: it reads the places, then signals what changed since the last check
            (an error on a place does not prevent the check of the others)

                return:
                    bool (True if all is good, False if the places can not be read, if a place can not be checked or if a manager is missing)
        """
        success = False

        with self._monitorLock:
            if self.domicileManager is not None and self.deviceManager is not None:
                success = self.read_places()
                devices = self.deviceManager.get_devices()

                for watched in list(self._watchedPlaces.values()):
                    try:
                        self.check_place(watched, devices)
                    except Exception as error:
                        # the text of the error can contain a secret: only its name is given
                        self.emit_monitor_event("failedCheck", f"{watched['place'].placeName}: {type(error).__name__}")
                        success = False

        return success

    def read_places(self):
        """
            method used by execute_check for update the list of the watched places: the new ones are added and the removed ones are forgotten

                return:
                    bool (False if they can not be read: the last known ones are kept)
        """
        result = self.domicileManager.read_domiciles()

        if result is not None:
            watchedPlaces = {}

            for domicile in result["domiciles"]:
                for place in domicile.domicilePlaces:
                    watched = self._watchedPlaces.get(place.placeId)

                    if watched is None:
                        watched = {"sensorsCount": 0, "measures": None, "detections": None, "signaledMeasures": {}, "signaledDetections": {}}

                    # the place can have a new name
                    watched["place"] = place
                    watchedPlaces[place.placeId] = watched

            self._watchedPlaces = watchedPlaces

        elif self._placesAreAvailable:
            self.emit_monitor_event("failedCheck", "places not available")

        self._placesAreAvailable = result is not None

        return result is not None

    def check_place(self, watched: dict, devices: list):
        """
            method used by execute_check for calculate the values of a place, then signal the changes

                return:
                    None
        """
        placeId = watched["place"].placeId
        isFirstCheck = watched["measures"] is None
        measures = PlaceTool.get_place_measures(placeId, devices)
        detections = PlaceTool.get_place_detections(placeId, devices)

        # before the events: on_event can use get_place_measures and get_place_detections
        watched["sensorsCount"] = len(PlaceTool.get_place_sensors(placeId, devices))
        watched["measures"] = measures
        watched["detections"] = detections

        if isFirstCheck:
            watched["signaledMeasures"] = {measureType: measure for measureType, measure in measures.items() if measure["value"] is not None}
            watched["signaledDetections"] = {detectionType: detection["isDetected"] for detectionType, detection in detections.items() if detection["isDetected"] is not None}
        else:
            self.signal_measures(watched)
            self.signal_detections(watched)

    def signal_measures(self, watched: dict):
        """
            method used by check_place for signal the measures which changed and the ones which are unknown now

                return:
                    None
        """
        signaledMeasures = watched["signaledMeasures"]

        # a measure without any sensor now (sensor removed, or moved to another place) is unknown too
        for measureType in sorted(signaledMeasures.keys() | watched["measures"].keys()):
            unknownMeasure = {"value": None, "unit": "", "sensorsCount": 0, "answeringSensorsCount": 0}
            oldMeasure = signaledMeasures.get(measureType, unknownMeasure)
            newMeasure = watched["measures"].get(measureType, unknownMeasure)
            eventClass = None

            if newMeasure["value"] is None:
                if oldMeasure["value"] is not None:
                    eventClass = PlaceMeasureLost

            elif oldMeasure["value"] is None or oldMeasure["unit"] != newMeasure["unit"]:
                eventClass = PlaceMeasureChanged

            # round: for python, 21.3 - 21.2 is a little more than 0.1, and 21.2 - 21.1 a little less
            elif oldMeasure["value"] != newMeasure["value"] and round(abs(newMeasure["value"] - oldMeasure["value"]), 6) >= self.get_measure_step(watched["place"], measureType):
                eventClass = PlaceMeasureChanged

            if eventClass is not None:
                signaledMeasures[measureType] = newMeasure
                extraData = {
                    "unit": newMeasure["unit"] or oldMeasure["unit"],
                    "sensorsCount": newMeasure["sensorsCount"],
                    "answeringSensorsCount": newMeasure["answeringSensorsCount"]
                }
                self.emit_place_event(eventClass, watched["place"], measureType, oldMeasure["value"], newMeasure["value"], extraData)

    def signal_detections(self, watched: dict):
        """
            method used by check_place for signal the detections which start, which end and the ones which are unknown now

                return:
                    None
        """
        signaledDetections = watched["signaledDetections"]

        for detectionType in sorted(signaledDetections.keys() | watched["detections"].keys()):
            unknownDetection = {"isDetected": None, "sensorsCount": 0, "answeringSensorsCount": 0}
            newDetection = watched["detections"].get(detectionType, unknownDetection)
            isKnown = detectionType in signaledDetections
            wasDetected = signaledDetections.get(detectionType)
            isDetected = newDetection["isDetected"]
            eventClass = None

            if isDetected != wasDetected:
                if isDetected is None:
                    eventClass = PlaceDetectionLost
                elif isDetected:
                    eventClass = PlaceDetectionStarted
                # first answer of the sensors: nothing was detected before, there is nothing to end
                elif isKnown:
                    eventClass = PlaceDetectionEnded

                signaledDetections[detectionType] = isDetected

            if eventClass is not None:
                extraData = {"sensorsCount": newDetection["sensorsCount"], "answeringSensorsCount": newDetection["answeringSensorsCount"]}
                self.emit_place_event(eventClass, watched["place"], detectionType, wasDetected, isDetected, extraData)

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class PlaceMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorStarted import PlaceMonitorStarted
        from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorStopped import PlaceMonitorStopped
        from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedStartPlaceMonitor import FailedStartPlaceMonitor
        from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedStopPlaceMonitor import FailedStopPlaceMonitor
        from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedCheckPlaces import FailedCheckPlaces

        return {
            "started": PlaceMonitorStarted,
            "stopped": PlaceMonitorStopped,
            "failedStart": FailedStartPlaceMonitor,
            "failedStop": FailedStopPlaceMonitor,
            "failedCheck": FailedCheckPlaces
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the place and its new value

                example:
                    "place measure changed: Salon: temperature 21.5 °C"

                return:
                    str
        """
        text = Monitor.get_event_text(self, event)

        if self.check_attribute_type_conformity(event, PlaceOperationEvent):
            details = [event.placeAttributeName, event.placeNewValue, event.extraData.get("unit", "")]

            # the class of the event already says if the detection starts or ends, and a lost measure has no value
            if self.check_attribute_type_conformity(event, PlaceMeasureChanged) == False:
                details = [event.placeAttributeName]

            text = f"{event.event}: {event.targetPlaceName}: {' '.join(detail for detail in details if detail != '')}"

        return text

    def emit_place_event(self, eventClass: type, place: Place, attributeName: str, oldValue, newValue, extraData: dict):
        """
            method used for create an event about a place and emit it
            (attributeName: type of the measure or of the detection, None for an unknown value)

                return:
                    bool
        """
        event = eventClass(placeAttributeName=attributeName, placeOldValue=DomicileTool.get_value_text(oldValue), placeNewValue=DomicileTool.get_value_text(newValue), extraData=extraData, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_instance(place)

        return self.emit_event(event)

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{Monitor.__str__(self)}\
                monitorSensorCount: {self.monitorSensorCount}\n\
                monitorPlaceCount: {self.monitorPlaceCount}\n")
        else:
            return NOT_CONFORM_TEXT
