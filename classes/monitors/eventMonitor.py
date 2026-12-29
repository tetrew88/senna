"""extra import"""
import time
from collections import deque

"""core imports"""
from globalValues import ALERT_ENDED
from globalValues import ALERT_STARTED
from globalValues import ALERT_UNCHANGED
from globalValues import EVENT_FLOOD_ALERT
from globalValues import MAX_KEPT_EVENT_TIMES
from globalValues import MAX_RECEIVED_EVENT_UUIDS
from globalValues import MAX_REPEATED_ERRORS
from globalValues import MAX_SOURCE_EVENTS
from globalValues import MAX_UNTREATED_ERRORS
from globalValues import MAX_WATCHED_EVENT_NAMES
from globalValues import OTHER_EVENT_NAMES
from globalValues import REPEATED_ERROR_ALERT
from globalValues import REPEATED_ERROR_PERIOD
from globalValues import SILENT_SOURCE_ALERT
from globalValues import SOURCE_EVENT_PERIOD
from globalValues import SOURCE_SILENCE_DURATION
from globalValues import UNTREATED_ERROR_ALERT
from globalValues import UNTREATED_ERROR_DELAY
from classes.monitors.monitor import *
from classes.events.applicationEvents.applicationOperationEvents.applicationCrashed import ApplicationCrashed
from classes.events.eventEvents.eventRoutingEvents.eventRoutingEvent import EventRoutingEvent
from classes.events.modEvents.modOperationEvents.modCrashed import ModCrashed
from classes.events.processEvents.processOperationEvents.processCrashed import ProcessCrashed

"""basic values"""
BASIC_DESCRIPTION = "instance of event monitor"
BASIC_CLASS_DESCRIPTION = "class which follows the events of the other classes and signals the unusual situations: repeated errors, too many events, silent sources, untreated errors"

class EventMonitor(Monitor):
    """
        class which follows the events of the other classes and signals the unusual situations: repeated errors, too many events, silent sources, untreated errors
        (it only signals: it never modifies, treats or blocks an event)
            heritage:
                MainClass
                Monitor

            example:
                class MyEventMonitor(EventMonitor):
                    def on_event(self, event):
                        if isinstance(event, RepeatedErrorDetected):
                            print(event.alertEventName, "comes back again and again")

                eventMonitor = MyEventMonitor(monitorName="events", logFilePath="logs/events.log", readOnly=False)
                eventMonitor.watch_source("garage", 120)
                eventMonitor.start()

                class MyProcessMonitor(ProcessMonitor):
                    def on_event(self, event):
                        # one line in the on_event of each class to follow
                        eventMonitor.receive_event(event)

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

                maxRepeatedErrors: int (0: not checked)
                repeatedErrorPeriod: int or float (in seconds)
                maxSourceEvents: int (0: not checked)
                sourceEventPeriod: int or float (in seconds)
                untreatedErrorDelay: int or float (in seconds, 0: not checked)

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

                event monitor informations:
                    maxRepeatedErrors: number of times the same error of the same source can come during the period before the alert (int (0: not checked))
                    repeatedErrorPeriod: duration of this period, in seconds: the alert ends after a whole period without this error (float)
                    maxSourceEvents: number of events a source can give during the period before the alert (int (0: not checked))
                    sourceEventPeriod: duration of this period, in seconds: the alert ends when there are less than half of the events (float)
                    untreatedErrorDelay: duration given to the program for treat an error, in seconds, see treat of Event (float (0: not checked))

                monitor work informations (never saved: a monitor loaded from a dict is not started, it has no count, no alert and no watched source):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorEventCount: number of received events, without the ignored ones (int) (readonly)
                    monitorErrorCount: number of errors in these events, see is_error (int) (readonly)
                    monitorLastEventDatetime: datetime of the last received event, in UTC (datetime (None: no event)) (readonly)
                    monitorAlertCount: number of alerts in progress (int) (readonly)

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

            alerts (one event at the beginning, one event at the end, nothing between them):
                RepeatedErrorDetected, RepeatedErrorEnded: the same error of the same source comes back again and again
                EventFloodDetected, EventFloodEnded: a source gives too many events
                SilentSourceDetected, SilentSourceEnded: a source of watch_source does not give any event anymore
                UntreatedErrorDetected, UntreatedErrorEnded: one or several errors wait for treat since too long

            ignored events:
                - the events of routing: a program which follows the events and gives some would never stop
                - the events of all the event monitors, for the same reason
                - an event already received: two classes can give the same one (the ModManager and its ModMonitor)

            limits:
                - the monitor only knows the events given to receive_event
                - an alert is given at the next check, not immediately
                - only the names of the classes, the names of the sources and the counts are kept and written: never the text of an event
                - an untreated error is kept until it is treated, the oldest ones are forgotten over MAX_UNTREATED_ERRORS

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    check_max_count_conformity: method used for check if a value can be a maximum number of events, between 0 and MAX_KEPT_EVENT_TIMES (return: bool)
                    check_delay_conformity: method used for check if a value can be a delay in seconds, 0 or more (return: bool)
                    get_recent_count: method used for count the times which are in the period (return: int)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: EventMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: EventMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: EventMonitor)

                check methods:
                    check_maxRepeatedErrors_conformity: method used for check the conformity of the maxRepeatedErrors attribute (return: bool)
                    check_repeatedErrorPeriod_conformity: method used for check the conformity of the repeatedErrorPeriod attribute (return: bool)
                    check_maxSourceEvents_conformity: method used for check the conformity of the maxSourceEvents attribute (return: bool)
                    check_sourceEventPeriod_conformity: method used for check the conformity of the sourceEventPeriod attribute (return: bool)
                    check_untreatedErrorDelay_conformity: method used for check the conformity of the untreatedErrorDelay attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                reception methods:
                    receive_event: method used for give an event to the monitor, called by the on_event of the other classes (return: bool (False if the event is ignored))
                    count_name: method used by receive_event for count an event under a name (return: None)
                    add_event_time: method used by receive_event for keep the time of an event (return: None)

                methods written again by the mods:
                    is_event_ignored: method used for know if an event must not be followed (return: bool)
                    is_error: method used for know if an event announces a problem (return: bool)

                source methods:
                    watch_source: method used for be warned when a source does not give any event anymore (return: bool)
                    unwatch_source: method used for stop to watch the silence of a source (return: bool)

                get methods:
                    get_watched_sources: method used for get the watched sources (return: dict)
                    get_event_counts: method used for get the number of received events of each class (return: dict)
                    get_source_counts: method used for get the number of received events of each source (return: dict)
                    get_untreated_errors: method used for get the errors which wait for treat since too long (return: list of Event)
                    get_alerts: method used for get the alerts in progress (return: dict)
                    get_alert_name: method used for get the name of an alert (return: str)

                reset methods:
                    reset_counts: method used for start again all the counts from 0 (return: bool)

                event check methods:
                    execute_check: work of the monitor, called at each check (return: bool (True if there is no alert))
                    check_repeated_errors: method used for check the errors which come back (return: bool (True if there is no alert))
                    check_event_floods: method used for check the number of events of each source (return: bool (True if there is no alert))
                    check_silent_sources: method used for check the silence of the watched sources (return: bool (True if there is no alert))
                    check_untreated_errors: method used for check the errors which wait for treat (return: bool (True if there is no alert))
                    check_event_times: method used by the two first checks, they only have different limits (return: bool (True if there is no alert))
                    end_unwatched_alerts: method used for end the alerts of what is not watched anymore (return: list of str (names of these alerts))

                alert methods:
                    update_alert: method used for start or end an alert and emit its event (return: str (ALERT_STARTED, ALERT_ENDED or ALERT_UNCHANGED))

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict)
                    get_event_text: method used for get the text of an event written in the log (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)

                update methods:
                    update: method used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, maxRepeatedErrors: int = MAX_REPEATED_ERRORS, repeatedErrorPeriod: float = REPEATED_ERROR_PERIOD, maxSourceEvents: int = MAX_SOURCE_EVENTS, sourceEventPeriod: float = SOURCE_EVENT_PERIOD, untreatedErrorDelay: float = UNTREATED_ERROR_DELAY, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "EventMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EventMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_max_count_conformity(maxRepeatedErrors):
                if self.check_duration_conformity(repeatedErrorPeriod):
                    if self.check_max_count_conformity(maxSourceEvents):
                        if self.check_duration_conformity(sourceEventPeriod):
                            if self.check_delay_conformity(untreatedErrorDelay):
                                self._maxRepeatedErrors = maxRepeatedErrors
                                self._repeatedErrorPeriod = float(repeatedErrorPeriod)
                                self._maxSourceEvents = maxSourceEvents
                                self._sourceEventPeriod = float(sourceEventPeriod)
                                self._untreatedErrorDelay = float(untreatedErrorDelay)

                                # events received since the beginning: never saved
                                self._monitorEventCount = 0
                                self._monitorErrorCount = 0
                                self._monitorLastEventDatetime = None
                                self._eventCounts = {}
                                self._sourceCounts = {}

                                # uuid of the last received events: an event given by two classes is counted only one time
                                self._receivedUuids = {}

                                # last times of each error and of each source: {(name of the event, name of the source): {"times": deque, "eventCount": int, "limitIsReached": bool}}
                                self._errorTimes = {}
                                self._sourceTimes = {}

                                # errors which can still be treated: {uuid of the event: {"event": Event, "time": float}}
                                self._waitingErrors = {}

                                # {name of the source: {"maxSilence": float, "lastTime": float}}
                                self._watchedSources = {}

                                # alerts in progress: {name of the alert: event which started it}
                                self._alerts = {}

                                # lock of the received events: it is kept a very short time, never during on_event or the writing of the log,
                                # receive_event never waits for a check: it can be called by any on_event
                                self._receptionLock = threading.RLock()
                            else:
                                raise TypeError("untreatedErrorDelay must be a number of seconds, 0 or more")
                        else:
                            raise TypeError("sourceEventPeriod must be a number of seconds, more than 0")
                    else:
                        raise TypeError("maxSourceEvents must be an int between 0 and MAX_KEPT_EVENT_TIMES")
                else:
                    raise TypeError("repeatedErrorPeriod must be a number of seconds, more than 0")
            else:
                raise TypeError("maxRepeatedErrors must be an int between 0 and MAX_KEPT_EVENT_TIMES")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_max_count_conformity(maxCount):
        """
            method used for check if a value can be a maximum number of events: between 0 and MAX_KEPT_EVENT_TIMES
            (the time of each event is kept: without limit, the memory could be full)
            (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        maxCountIsConform = False

        if MainClass.check_attribute_type_conformity(maxCount, int) and MainClass.check_attribute_type_conformity(maxCount, bool) == False:
            if 0 <= maxCount <= MAX_KEPT_EVENT_TIMES:
                maxCountIsConform = True

        return maxCountIsConform

    @staticmethod
    def check_delay_conformity(delay):
        """
            method used for check if a value can be a delay in seconds: 0 or more
            (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        delayIsConform = False

        if Monitor.check_duration_conformity(delay):
            delayIsConform = True
        elif MainClass.check_attribute_type_conformity(delay, (int, float)) and MainClass.check_attribute_type_conformity(delay, bool) == False and delay == 0:
            delayIsConform = True

        return delayIsConform

    @staticmethod
    def get_recent_count(times, period: float, now: float):
        """
            method used for count the times which are in the period
            (times and now are given by time.monotonic: clock which never goes back, even if the hour of the computer is changed)

                return:
                    int
        """
        count = 0

        for eventTime in times:
            if now - eventTime <= period:
                count += 1

        return count

    ###Properties###
    @property
    def maxRepeatedErrors(self):
        return self._maxRepeatedErrors

    @maxRepeatedErrors.setter
    def maxRepeatedErrors(self, value):
        if self.readOnly == False:
            if self.check_max_count_conformity(value):
                with self._receptionLock:
                    self._maxRepeatedErrors = value

                    # counted with the old value: the check starts again from 0
                    self._errorTimes = {}

                self.update_update_informations()
            else:
                raise TypeError("maxRepeatedErrors must be an int between 0 and MAX_KEPT_EVENT_TIMES")
        else:
            raise PermissionError("readOnly class")

    @property
    def repeatedErrorPeriod(self):
        return self._repeatedErrorPeriod

    @repeatedErrorPeriod.setter
    def repeatedErrorPeriod(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                with self._receptionLock:
                    self._repeatedErrorPeriod = float(value)

                    # counted with the old value: the check starts again from 0
                    self._errorTimes = {}

                self.update_update_informations()
            else:
                raise TypeError("repeatedErrorPeriod must be a number of seconds, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def maxSourceEvents(self):
        return self._maxSourceEvents

    @maxSourceEvents.setter
    def maxSourceEvents(self, value):
        if self.readOnly == False:
            if self.check_max_count_conformity(value):
                with self._receptionLock:
                    self._maxSourceEvents = value

                    # counted with the old value: the check starts again from 0
                    self._sourceTimes = {}

                self.update_update_informations()
            else:
                raise TypeError("maxSourceEvents must be an int between 0 and MAX_KEPT_EVENT_TIMES")
        else:
            raise PermissionError("readOnly class")

    @property
    def sourceEventPeriod(self):
        return self._sourceEventPeriod

    @sourceEventPeriod.setter
    def sourceEventPeriod(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                with self._receptionLock:
                    self._sourceEventPeriod = float(value)

                    # counted with the old value: the check starts again from 0
                    self._sourceTimes = {}

                self.update_update_informations()
            else:
                raise TypeError("sourceEventPeriod must be a number of seconds, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def untreatedErrorDelay(self):
        return self._untreatedErrorDelay

    @untreatedErrorDelay.setter
    def untreatedErrorDelay(self, value):
        if self.readOnly == False:
            if self.check_delay_conformity(value):
                with self._receptionLock:
                    self._untreatedErrorDelay = float(value)

                    # counted with the old value: the check starts again from 0
                    self._waitingErrors = {}

                self.update_update_informations()
            else:
                raise TypeError("untreatedErrorDelay must be a number of seconds, 0 or more")
        else:
            raise PermissionError("readOnly class")

    @property
    def monitorEventCount(self):
        return self._monitorEventCount

    @monitorEventCount.setter
    def monitorEventCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorErrorCount(self):
        return self._monitorErrorCount

    @monitorErrorCount.setter
    def monitorErrorCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorLastEventDatetime(self):
        return self._monitorLastEventDatetime

    @monitorLastEventDatetime.setter
    def monitorLastEventDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorAlertCount(self):
        return len(self._alerts)

    @monitorAlertCount.setter
    def monitorAlertCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_maxRepeatedErrors_conformity(self):
        """
            method used for check the maxRepeatedErrors attribute conformity

                return:
                    bool
        """
        maxRepeatedErrorsIsConform = False

        if self.check_max_count_conformity(self.maxRepeatedErrors):
            maxRepeatedErrorsIsConform = True

        return maxRepeatedErrorsIsConform

    def check_repeatedErrorPeriod_conformity(self):
        """
            method used for check the repeatedErrorPeriod attribute conformity

                return:
                    bool
        """
        repeatedErrorPeriodIsConform = False

        if self.check_attribute_type_conformity(self.repeatedErrorPeriod, float) and self.check_duration_conformity(self.repeatedErrorPeriod):
            repeatedErrorPeriodIsConform = True

        return repeatedErrorPeriodIsConform

    def check_maxSourceEvents_conformity(self):
        """
            method used for check the maxSourceEvents attribute conformity

                return:
                    bool
        """
        maxSourceEventsIsConform = False

        if self.check_max_count_conformity(self.maxSourceEvents):
            maxSourceEventsIsConform = True

        return maxSourceEventsIsConform

    def check_sourceEventPeriod_conformity(self):
        """
            method used for check the sourceEventPeriod attribute conformity

                return:
                    bool
        """
        sourceEventPeriodIsConform = False

        if self.check_attribute_type_conformity(self.sourceEventPeriod, float) and self.check_duration_conformity(self.sourceEventPeriod):
            sourceEventPeriodIsConform = True

        return sourceEventPeriodIsConform

    def check_untreatedErrorDelay_conformity(self):
        """
            method used for check the untreatedErrorDelay attribute conformity

                return:
                    bool
        """
        untreatedErrorDelayIsConform = False

        if self.check_attribute_type_conformity(self.untreatedErrorDelay, float) and self.check_delay_conformity(self.untreatedErrorDelay):
            untreatedErrorDelayIsConform = True

        return untreatedErrorDelayIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Monitor.check_attributes_conformity(self):
            if (self.check_maxRepeatedErrors_conformity() and self.check_repeatedErrorPeriod_conformity()
                    and self.check_maxSourceEvents_conformity() and self.check_sourceEventPeriod_conformity()
                    and self.check_untreatedErrorDelay_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """reception methods"""
    def receive_event(self, event: Event):
        """
            method used for give an event to the monitor: call it in the on_event of each class to follow
                - the event is only counted here, the alerts are given by the next check: the class which calls never waits
                - a locked monitor continues to receive

                example:
                    class MyServer(NetworkServer):
                        def on_event(self, event):
                            eventMonitor.receive_event(event)

                return:
                    bool (False if the value is not an event, or if the event is ignored)
        """
        success = False

        if self.check_attribute_type_conformity(event, Event) and self.is_event_ignored(event) == False:
            eventName = type(event).__name__
            sourceName = event.sourceName
            isError = self.is_error(event)

            with self._receptionLock:
                if event.uuid not in self._receivedUuids:
                    now = time.monotonic()
                    self._receivedUuids[event.uuid] = True

                    # a dict keeps the order of its keys: the first one is the oldest
                    if len(self._receivedUuids) > MAX_RECEIVED_EVENT_UUIDS:
                        self._receivedUuids.pop(next(iter(self._receivedUuids)))

                    self._monitorEventCount += 1
                    self._monitorLastEventDatetime = datetime.now(timezone.utc)
                    self.count_name(self._eventCounts, eventName)
                    self.count_name(self._sourceCounts, sourceName)

                    if sourceName in self._watchedSources:
                        self._watchedSources[sourceName]["lastTime"] = now

                    # "": the events of all the classes are counted together
                    self.add_event_time(self._sourceTimes, "", sourceName, self.maxSourceEvents, self.sourceEventPeriod, now)

                    if isError:
                        self._monitorErrorCount += 1
                        self.add_event_time(self._errorTimes, eventName, sourceName, self.maxRepeatedErrors, self.repeatedErrorPeriod, now)

                        if self.untreatedErrorDelay > 0:
                            self._waitingErrors[event.uuid] = {"event": event, "time": now}

                            if len(self._waitingErrors) > MAX_UNTREATED_ERRORS:
                                self._waitingErrors.pop(next(iter(self._waitingErrors)))

                    success = True

        return success

    def count_name(self, counts: dict, name: str):
        """
            method used by receive_event for count an event under a name
            (too many different names: the new ones are counted together, under OTHER_EVENT_NAMES)

                return:
                    None
        """
        if name not in counts and len(counts) >= MAX_WATCHED_EVENT_NAMES:
            name = OTHER_EVENT_NAMES

        counts[name] = counts.get(name, 0) + 1

    def add_event_time(self, eventTimes: dict, eventName: str, sourceName: str, maxCount: int, period: float, now: float):
        """
            method used by receive_event for keep the time of an event
            (only the last times are kept: when the oldest one is in the period, the limit is reached)

                return:
                    None
        """
        if maxCount > 0:
            key = (eventName, sourceName)

            if key not in eventTimes:
                if len(eventTimes) >= MAX_WATCHED_EVENT_NAMES:
                    eventTimes.pop(next(iter(eventTimes)))

                # deque: list with a maximum size, the oldest value leaves when a new one arrives
                eventTimes[key] = {"times": deque(maxlen=maxCount), "eventCount": 0, "limitIsReached": False}

            watched = eventTimes[key]
            watched["times"].append(now)
            watched["eventCount"] += 1

            # kept until the next check: a short flood finished before it is signaled too
            if len(watched["times"]) == maxCount and now - watched["times"][0] <= period:
                watched["limitIsReached"] = True

    """methods written again by the mods"""
    def is_event_ignored(self, event: Event):
        """
            method used for know if an event must not be followed: written again for ignore other events
            (keep the result of the EventMonitor: without it, two monitors which follow each other would never stop)

                example:
                    class MyEventMonitor(EventMonitor):
                        def is_event_ignored(self, event):
                            return EventMonitor.is_event_ignored(self, event) or isinstance(event, MessageReceived)

                return:
                    bool
        """
        # imported here and not at the beginning of the file: these events import the class EventMonitor
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorEvent import EventMonitorEvent

        return self.check_attribute_type_conformity(event, (EventRoutingEvent, EventMonitorEvent))

    def is_error(self, event: Event):
        """
            method used for know if an event announces a problem: written again for add or remove some events
            (an Error, a crash, or an event whose level is medium or high, example: HostUnreachable)

                return:
                    bool
        """
        eventIsError = False

        if self.check_attribute_type_conformity(event, (Error, ProcessCrashed, ApplicationCrashed, ModCrashed)) or event.eventLevel >= LEVEL_MEDIUM:
            eventIsError = True

        return eventIsError

    """source methods"""
    def watch_source(self, sourceName: str, maxSilence: float = SOURCE_SILENCE_DURATION):
        """
            method used for be warned when a source does not give any event anymore
                - sourceName: sourceName of the class which gives the events
                - maxSilence: duration in seconds without event before the alert, it starts now

                return:
                    bool (False if the monitor is locked, or if a value is not conform)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(sourceName, str) and self.check_duration_conformity(maxSilence):
            with self._receptionLock:
                self._watchedSources[sourceName] = {"maxSilence": float(maxSilence), "lastTime": time.monotonic()}
                success = True

        return success

    def unwatch_source(self, sourceName: str):
        """
            method used for stop to watch the silence of a source, its events are still counted

                return:
                    bool (False if the monitor is locked, or if the source is not watched)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(sourceName, str):
            with self._receptionLock:
                if sourceName in self._watchedSources:
                    self._watchedSources.pop(sourceName)
                    success = True

        return success

    """get methods"""
    def get_watched_sources(self):
        """
            method used for get the sources watched by watch_source

                return:
                    dict ({name of the source: maximum duration of its silence, in seconds})
        """
        with self._receptionLock:
            return {name: watched["maxSilence"] for name, watched in self._watchedSources.items()}

    def get_event_counts(self):
        """
            method used for get the number of received events of each class

                return:
                    dict ({name of the class: number of events})
        """
        with self._receptionLock:
            return self._eventCounts.copy()

    def get_source_counts(self):
        """
            method used for get the number of received events of each source

                return:
                    dict ({name of the source: number of events})
        """
        with self._receptionLock:
            return self._sourceCounts.copy()

    def get_untreated_errors(self):
        """
            method used for get the errors which wait for treat since more than untreatedErrorDelay, the oldest first
            (these are the received events, not copies: the program can call their treat method)

                return:
                    list of Event
        """
        untreatedErrors = []
        now = time.monotonic()

        with self._receptionLock:
            # list: a copy, the values are removed during the loop
            for eventUuid, waiting in list(self._waitingErrors.items()):
                event = waiting["event"]

                if event.processed or event.isExpired:
                    self._waitingErrors.pop(eventUuid)
                elif now - waiting["time"] > self.untreatedErrorDelay:
                    untreatedErrors.append(event)

        return untreatedErrors

    def get_alerts(self):
        """
            method used for get the alerts in progress

                return:
                    dict ({name of the alert: event which started it})
        """
        # copy: the monitor can start or end an alert at the same time
        return self._alerts.copy()

    def get_alert_name(self, alertName: str, eventName: str = "", sourceName: str = ""):
        """
            method used for get the name of an alert: each error and each source has its own alerts
            (alertName: REPEATED_ERROR_ALERT, EVENT_FLOOD_ALERT, SILENT_SOURCE_ALERT or UNTREATED_ERROR_ALERT)

                return:
                    str (example: "repeatedError: HostUnreachable: garage")
        """
        name = alertName

        if eventName != "":
            name = f"{name}: {eventName}"

        if sourceName != "":
            name = f"{name}: {sourceName}"

        return name

    """reset methods"""
    def reset_counts(self):
        """
            method used for start again all the counts from 0 (the alerts in progress and the watched sources do not change)

                return:
                    bool (False if the monitor is locked)
        """
        success = False

        if self.readOnly == False:
            with self._receptionLock:
                self._monitorEventCount = 0
                self._monitorErrorCount = 0
                self._eventCounts = {}
                self._sourceCounts = {}
                success = True

        return success

    """event check methods"""
    def execute_check(self):
        """
            work of the monitor, called at each check
            (an error in a check does not prevent the others)

                return:
                    bool (True if there is no alert)
        """
        success = True

        for check in (self.check_repeated_errors, self.check_event_floods, self.check_silent_sources, self.check_untreated_errors):
            try:
                if check() == False:
                    success = False
            except Exception as error:
                # the text of the error can contain a secret: only its name is given
                self.emit_monitor_event("failedCheck", type(error).__name__)
                success = False

        return success

    def check_repeated_errors(self):
        """
            method used for check the errors which come back again and again
            (the alert ends after a whole period without this error)

                return:
                    bool (True if there is no alert)
        """
        with self._receptionLock:
            eventTimes = self._errorTimes
            period = self.repeatedErrorPeriod

        return self.check_event_times(REPEATED_ERROR_ALERT, eventTimes, period, 1)

    def check_event_floods(self):
        """
            method used for check the number of events of each source
            (the alert ends when there are less than half of the maximum: a number which moves around only one limit would give an alert at each check)

                return:
                    bool (True if there is no alert)
        """
        with self._receptionLock:
            eventTimes = self._sourceTimes
            period = self.sourceEventPeriod
            normalCount = max(1, self.maxSourceEvents / 2)

        return self.check_event_times(EVENT_FLOOD_ALERT, eventTimes, period, normalCount)

    def check_event_times(self, alertName: str, eventTimes: dict, period: float, normalCount: float):
        """
            method used by check_repeated_errors and check_event_floods: start the alerts whose limit is reached, end the others
            (normalCount: the alert ends when there are less events than this number in the period)

                return:
                    bool (True if there is no alert)
        """
        # the situations are read first, the events are emitted after: on_event is never called with the lock of the reception
        situations = []

        with self._receptionLock:
            now = time.monotonic()

            # list: a copy, the values are removed during the loop
            for key, watched in list(eventTimes.items()):
                name = self.get_alert_name(alertName, key[0], key[1])
                recentCount = self.get_recent_count(watched["times"], period, now)
                isAlert = watched["limitIsReached"] or (name in self._alerts and recentCount >= normalCount)
                situations.append((name, isAlert, key[0], key[1], watched["eventCount"]))
                watched["limitIsReached"] = False

                if isAlert == False:
                    # the next alert only counts its own events
                    watched["eventCount"] = recentCount

                    if recentCount == 0:
                        eventTimes.pop(key)

        success = True

        for name, isAlert, eventName, sourceName, eventCount in situations:
            self.update_alert(alertName, name, isAlert, eventName, sourceName, eventCount)

            if isAlert:
                success = False

        self.end_unwatched_alerts(alertName, [situation[0] for situation in situations])

        return success

    def check_silent_sources(self):
        """
            method used for check the silence of the sources given to watch_source

                return:
                    bool (True if there is no alert)
        """
        situations = []

        with self._receptionLock:
            now = time.monotonic()

            for sourceName, watched in self._watchedSources.items():
                isSilent = now - watched["lastTime"] > watched["maxSilence"]
                situations.append((self.get_alert_name(SILENT_SOURCE_ALERT, sourceName=sourceName), isSilent, sourceName))

        success = True

        for name, isSilent, sourceName in situations:
            self.update_alert(SILENT_SOURCE_ALERT, name, isSilent, "", sourceName, 0)

            if isSilent:
                success = False

        self.end_unwatched_alerts(SILENT_SOURCE_ALERT, [situation[0] for situation in situations])

        return success

    def check_untreated_errors(self):
        """
            method used for check the errors which wait for treat since too long: only one alert for all of them, see get_untreated_errors

                return:
                    bool (True if there is no alert)
        """
        untreatedErrors = self.get_untreated_errors()
        eventNames = {type(event).__name__ for event in untreatedErrors}
        sourceNames = {event.sourceName for event in untreatedErrors}
        eventName = ""
        sourceName = ""

        # several names: the event of the alert can not choose one of them
        if len(eventNames) == 1:
            eventName = eventNames.pop()

        if len(sourceNames) == 1:
            sourceName = sourceNames.pop()

        isAlert = len(untreatedErrors) > 0
        self.update_alert(UNTREATED_ERROR_ALERT, UNTREATED_ERROR_ALERT, isAlert, eventName, sourceName, len(untreatedErrors))

        return isAlert == False

    def end_unwatched_alerts(self, alertName: str, watchedNames: list):
        """
            method used for end the alerts of what is not watched anymore: source removed by unwatch_source, or setting changed
            (alertName: only the alerts of this kind are checked)

                return:
                    list of str (names of the ended alerts)
        """
        endedNames = []

        for name, event in self.get_alerts().items():
            # the name is alone when the source has no name
            if (name == alertName or name.startswith(f"{alertName}: ")) and name not in watchedNames:
                self.update_alert(alertName, name, False, event.alertEventName, event.alertSourceName, event.alertEventCount, "not watched anymore")
                endedNames.append(name)

        return endedNames

    """alert methods"""
    def update_alert(self, alertName: str, name: str, isAlert: bool, eventName: str = "", sourceName: str = "", eventCount: int = 0, subEvent: str = ""):
        """
            method used for start or end an alert and emit its event, nothing is done if the situation does not change
                - alertName: kind of alert, its classes are the "alertNameDetected" and the "alertNameEnded" of get_event_classes
                - name: name of the alert in get_alerts, see get_alert_name

                return:
                    str (ALERT_STARTED, ALERT_ENDED or ALERT_UNCHANGED)
        """
        change = ALERT_UNCHANGED
        operation = ""

        with self._monitorLock:
            if isAlert and name not in self._alerts:
                change = ALERT_STARTED
                operation = f"{alertName}Detected"
            elif isAlert == False and name in self._alerts:
                change = ALERT_ENDED
                operation = f"{alertName}Ended"

            if change != ALERT_UNCHANGED:
                event = self.get_event_classes()[operation](alertName=name, alertEventName=eventName, alertSourceName=sourceName, alertEventCount=eventCount, subEvent=subEvent, sourceName=self.sourceName, readOnly=False)

                # before the event: on_event already sees the new situation in get_alerts
                if change == ALERT_STARTED:
                    self._alerts[name] = event
                else:
                    self._alerts.pop(name)

                event.set_target_from_monitor(self)
                self.emit_event(event)

        return change

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class EventMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorStarted import EventMonitorStarted
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorStopped import EventMonitorStopped
        from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedStartEventMonitor import FailedStartEventMonitor
        from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedStopEventMonitor import FailedStopEventMonitor
        from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedCheckEvents import FailedCheckEvents
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorDetected import RepeatedErrorDetected
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorEnded import RepeatedErrorEnded
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventFloodDetected import EventFloodDetected
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventFloodEnded import EventFloodEnded
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.silentSourceDetected import SilentSourceDetected
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.silentSourceEnded import SilentSourceEnded
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.untreatedErrorDetected import UntreatedErrorDetected
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.untreatedErrorEnded import UntreatedErrorEnded

        return {
            "started": EventMonitorStarted,
            "stopped": EventMonitorStopped,
            "failedStart": FailedStartEventMonitor,
            "failedStop": FailedStopEventMonitor,
            "failedCheck": FailedCheckEvents,
            "repeatedErrorDetected": RepeatedErrorDetected,
            "repeatedErrorEnded": RepeatedErrorEnded,
            "eventFloodDetected": EventFloodDetected,
            "eventFloodEnded": EventFloodEnded,
            "silentSourceDetected": SilentSourceDetected,
            "silentSourceEnded": SilentSourceEnded,
            "untreatedErrorDetected": UntreatedErrorDetected,
            "untreatedErrorEnded": UntreatedErrorEnded
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the event, its source and the number of events of the alert

                return:
                    str (example: "repeated error detected: HostUnreachable, source: garage, events: 5")
        """
        # imported here and not at the beginning of the file: this event imports the class EventMonitor
        from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventMonitorAlertEvent import EventMonitorAlertEvent

        if self.check_attribute_type_conformity(event, EventMonitorAlertEvent):
            details = []

            if event.alertEventName != "":
                details.append(event.alertEventName)

            if event.alertSourceName != "":
                details.append(f"source: {event.alertSourceName}")

            if event.alertEventCount > 0:
                details.append(f"events: {event.alertEventCount}")

            if event.subEvent != "":
                details.append(event.subEvent)

            text = event.event

            if len(details) > 0:
                text = f"{text}: {', '.join(details)}"
        else:
            text = Monitor.get_event_text(self, event)

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = Monitor.get_event_log_level(self, event)

        # beginning of an alert
        if self.check_attribute_type_conformity(event, Error) == False and event.eventLevel >= LEVEL_MEDIUM:
            level = "WARNING"

        return level

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new values are used from the next event, without stopping the monitor)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "maxRepeatedErrors":
                        self.maxRepeatedErrors = updateData[key]
                        success = True

                    elif key == "repeatedErrorPeriod":
                        self.repeatedErrorPeriod = updateData[key]
                        success = True

                    elif key == "maxSourceEvents":
                        self.maxSourceEvents = updateData[key]
                        success = True

                    elif key == "sourceEventPeriod":
                        self.sourceEventPeriod = updateData[key]
                        success = True

                    elif key == "untreatedErrorDelay":
                        self.untreatedErrorDelay = updateData[key]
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
            (the received events, the alerts and the watched sources are not given: only the settings are saved)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = Monitor.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'maxRepeatedErrors': self.maxRepeatedErrors,
                    'repeatedErrorPeriod': self.repeatedErrorPeriod,
                    'maxSourceEvents': self.maxSourceEvents,
                    'sourceEventPeriod': self.sourceEventPeriod,
                    'untreatedErrorDelay': self.untreatedErrorDelay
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
                    self.maxRepeatedErrors = data['maxRepeatedErrors']
                    self.repeatedErrorPeriod = data['repeatedErrorPeriod']
                    self.maxSourceEvents = data['maxSourceEvents']
                    self.sourceEventPeriod = data['sourceEventPeriod']
                    self.untreatedErrorDelay = data['untreatedErrorDelay']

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
                maxRepeatedErrors: {self.maxRepeatedErrors}\n\
                repeatedErrorPeriod: {self.repeatedErrorPeriod}\n\
                maxSourceEvents: {self.maxSourceEvents}\n\
                sourceEventPeriod: {self.sourceEventPeriod}\n\
                untreatedErrorDelay: {self.untreatedErrorDelay}\n\
                monitorEventCount: {self.monitorEventCount}\n\
                monitorErrorCount: {self.monitorErrorCount}\n\
                monitorAlertCount: {self.monitorAlertCount}\n")
        else:
            return NOT_CONFORM_TEXT
