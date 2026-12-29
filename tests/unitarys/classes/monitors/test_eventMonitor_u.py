"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedCheckEvents import FailedCheckEvents
from classes.events.errors.eventErrors.eventRoutingErrors.failedRouteEvent import FailedRouteEvent
from classes.events.eventEvents.eventRoutingEvents.eventDispatched import EventDispatched
from classes.events.hostEvents.hostStateEvents.hostUnreachable import HostUnreachable
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventFloodDetected import EventFloodDetected
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventFloodEnded import EventFloodEnded
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorDetected import RepeatedErrorDetected
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorEnded import RepeatedErrorEnded
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.silentSourceDetected import SilentSourceDetected
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.silentSourceEnded import SilentSourceEnded
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.untreatedErrorDetected import UntreatedErrorDetected
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.untreatedErrorEnded import UntreatedErrorEnded
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorStarted import EventMonitorStarted
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorStopped import EventMonitorStopped
from classes.monitors import eventMonitor
from classes.monitors.eventMonitor import *
from tests.commons.commonClassTests_u import *

SETTING_VALUES = {
    "maxRepeatedErrors": (5, 3, [-1, 1.5, True, "3", None, 10001]),
    "repeatedErrorPeriod": (600.0, 30.0, [0, -1, True, "3", None]),
    "maxSourceEvents": (300, 10, [-1, 1.5, True, "3", None, 10001]),
    "sourceEventPeriod": (60.0, 20.0, [0, -1, True, "3", None]),
    "untreatedErrorDelay": (0.0, 40.0, [-1, True, "3", None])
}

class Test_eventMonitor_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the EventMonitor

            heritage:
                CommonClassTests_u

            attributes:
                now: hour of the simulated clock, changed by the tests
                monitor: class to test, the checks are done by the tests: it is not started in the background
                events: events received by on_event

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                static methods
                properties
                check methods
                reception and counts
                refused and ignored events
                event received two times
                errors
                too many names
                repeated error
                short repetition between two checks
                errors too far from each other
                each error has its own alert
                event flood
                checks disabled
                setting changed during an alert
                silent source
                source not watched anymore
                bad sources
                untreated errors
                expired and forgotten errors
                reset of the counts
                error in a check
                locked monitor
                start and stop
                event text and log level
                update
                from_dict
                refusal of the mother
                __str__
    """

    coreClass = EventMonitor

    def setUp(self):
        self.now = 1000.0
        clock = mock.patch.object(eventMonitor.time, "monotonic", side_effect=lambda: self.now)
        clock.start()
        self.addCleanup(clock.stop)
        self.monitor = EventMonitor(monitorName="testMonitor", monitorInterval=60, id=1, readOnly=False, maxRepeatedErrors=3, repeatedErrorPeriod=100, maxSourceEvents=10, sourceEventPeriod=20)
        self.instance = self.monitor
        self.events = []
        self.monitor.on_event = self.events.append

    def take_events(self):
        """
            method used for get the events given since the last call: (class, alertEventName, alertSourceName, alertEventCount)
        """
        events = [(type(event), event.alertEventName, event.alertSourceName, event.alertEventCount) for event in self.events]
        self.events.clear()
        return events

    def receive(self, eventClass=Event, count: int = 1, sourceName: str = "garage", **values):
        """
            method used for give some new events to the monitor
        """
        for _ in range(count):
            assert self.monitor.receive_event(eventClass(sourceName=sourceName, **values)) == True

    def test_class_conformity(self):
        assert isinstance(self.monitor, Monitor)
        assert self.monitor.classType == "EventMonitor"
        assert self.monitor.className == "EventMonitor"
        assert self.monitor.isConform == True

    def test_creation(self):
        monitor = EventMonitor()
        assert monitor.readOnly == True
        for name, (default, value, _) in SETTING_VALUES.items():
            assert getattr(monitor, name) == default
            created = getattr(EventMonitor(**{name: int(value)}), name)
            assert created == value and type(created) == type(default)
        assert (monitor.monitorEventCount, monitor.monitorErrorCount, monitor.monitorAlertCount, monitor.monitorLastEventDatetime) == (0, 0, 0, None)
        assert monitor.get_alerts() == monitor.get_event_counts() == monitor.get_source_counts() == monitor.get_watched_sources() == {}
        assert monitor.get_untreated_errors() == []

    def test_creation_with_bad_values(self):
        for name, (_, _, badValues) in SETTING_VALUES.items():
            for badValue in badValues:
                with self.assertRaisesRegex(TypeError, name):
                    EventMonitor(**{name: badValue})
        with self.assertRaises(TypeError):
            EventMonitor(monitorInterval=0)

    def test_static_methods(self):
        assert EventMonitor.check_max_count_conformity(0) == EventMonitor.check_max_count_conformity(10000) == True
        for delay, awaited in [(0, True), (0.0, True), (1.5, True), (-1, False), (False, False), ("0", False), (float("nan"), False), (float("inf"), False)]:
            assert EventMonitor.check_delay_conformity(delay) == awaited, delay
        assert EventMonitor.get_recent_count([1, 5, 9, 10], 5, 10) == 3
        assert EventMonitor.get_recent_count([], 5, 10) == 0

    def test_properties(self):
        for name, (_, value, badValues) in SETTING_VALUES.items():
            version = self.monitor.instanceVersion
            setattr(self.monitor, name, value)
            assert getattr(self.monitor, name) == value
            assert self.monitor.instanceVersion == version + 1
            for badValue in badValues:
                with self.assertRaisesRegex(TypeError, name):
                    setattr(self.monitor, name, badValue)
            assert getattr(self.monitor, name) == value

        for name in ("monitorEventCount", "monitorErrorCount", "monitorLastEventDatetime", "monitorAlertCount"):
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

        self.monitor.lock()
        for name, (_, value, _) in SETTING_VALUES.items():
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, value)

    def test_check_methods(self):
        for name in [*SETTING_VALUES, "monitorName"]:
            monitor = EventMonitor()
            assert getattr(monitor, f"check_{name}_conformity")() == True
            setattr(monitor, f"_{name}", None)
            assert getattr(monitor, f"check_{name}_conformity")() == False
            assert monitor.check_attributes_conformity() == False
            assert monitor.isConform == False
            assert monitor.to_dict() == {}

    def test_reception_and_counts(self):
        self.receive(count=2)
        self.receive(sourceName="garden")
        self.receive(HostUnreachable)
        assert self.monitor.monitorEventCount == 4
        assert self.monitor.monitorErrorCount == 1
        assert self.monitor.monitorLastEventDatetime.tzinfo == timezone.utc
        assert self.monitor.get_event_counts() == {"Event": 3, "HostUnreachable": 1}
        assert self.monitor.get_source_counts() == {"garage": 3, "garden": 1}
        # copies
        self.monitor.get_event_counts().clear()
        self.monitor.get_source_counts().clear()
        assert len(self.monitor.get_event_counts()) == len(self.monitor.get_source_counts()) == 2
        # the reception never gives an event
        assert self.events == []

    def test_refused_and_ignored_events(self):
        for value in (None, "event", 5, Event, ValueError(), MainClass()):
            assert self.monitor.receive_event(value) == False
        for eventClass in (EventDispatched, FailedRouteEvent, EventMonitorStarted, RepeatedErrorDetected, FailedCheckEvents):
            assert self.monitor.receive_event(eventClass()) == False, eventClass
        assert self.monitor.monitorEventCount == 0

    def test_event_received_two_times(self):
        event = Error()
        assert self.monitor.receive_event(event) == True
        assert self.monitor.receive_event(event) == False
        assert self.monitor.monitorEventCount == 1

        # only the last uuids are kept
        with mock.patch.object(eventMonitor, "MAX_RECEIVED_EVENT_UUIDS", 2):
            self.receive(count=2)
            assert len(self.monitor._receivedUuids) == 2
        assert self.monitor.receive_event(event) == True

    def test_errors(self):
        for event, awaited in [
            (Event(), False), (Event(eventLevel=LEVEL_LOW), False), (Event(eventLevel=LEVEL_MEDIUM), True), (Event(eventLevel=LEVEL_HIGH), True),
            (Error(), True), (ProcessCrashed(), True), (ApplicationCrashed(), True), (ModCrashed(), True), (HostUnreachable(), True)
        ]:
            assert self.monitor.is_error(event) == awaited, event

    def test_too_many_names(self):
        with mock.patch.object(eventMonitor, "MAX_WATCHED_EVENT_NAMES", 2):
            for sourceName in ("a", "b", "c", "d", "a"):
                self.receive(sourceName=sourceName)
        assert self.monitor.get_source_counts() == {"a": 2, "b": 1, OTHER_EVENT_NAMES: 2}
        assert len(self.monitor._sourceTimes) == 2

    def test_repeated_error(self):
        self.receive(Error, 2)
        assert self.monitor.check() == True
        self.now += 50
        self.receive(Error, 2)
        assert self.monitor.check() == False
        name = "repeatedError: Error: garage"
        event = self.events[0]
        assert list(self.monitor.get_alerts().items()) == [(name, event)]
        assert (event.alertName, event.targetMonitorName, event.targetMonitorEventCount, event.targetMonitorAlertCount) == (name, "testMonitor", 4, 1)
        assert self.take_events() == [(RepeatedErrorDetected, "Error", "garage", 4)]

        # one more error: the alert continues, nothing is given
        self.now += 90
        self.receive(Error)
        assert self.monitor.check() == False
        self.now += 100
        assert self.monitor.check() == False
        assert self.take_events() == []

        # a whole period without error
        self.now += 1
        assert self.monitor.check() == True
        assert self.events[0].targetMonitorAlertCount == 0
        assert self.take_events() == [(RepeatedErrorEnded, "Error", "garage", 5)]
        assert self.monitor.get_alerts() == {}
        assert self.monitor._errorTimes == {}

    def test_short_repetition_between_two_checks(self):
        self.receive(Error, 3)
        self.now += 1000
        assert self.monitor.check() == False
        assert self.monitor.check() == True
        assert self.take_events() == [(RepeatedErrorDetected, "Error", "garage", 3), (RepeatedErrorEnded, "Error", "garage", 3)]

    def test_errors_too_far_from_each_other(self):
        for _ in range(6):
            self.receive(Error)
            assert self.monitor.check() == True
            self.now += 51
        assert self.events == []

    def test_each_error_has_its_own_alert(self):
        self.receive(Error, 2)
        self.receive(Error, 2, sourceName="garden")
        self.receive(HostUnreachable, 2)
        assert self.monitor.check() == True
        self.receive(Error)
        self.receive(HostUnreachable)
        assert self.monitor.check() == False
        assert self.take_events() == [(RepeatedErrorDetected, "Error", "garage", 3), (RepeatedErrorDetected, "HostUnreachable", "garage", 3)]
        assert self.monitor.monitorAlertCount == 2

    def test_event_flood(self):
        self.receive(count=9)
        self.receive(count=9, sourceName="garden")
        assert self.monitor.check() == True
        self.receive()
        assert self.monitor.check() == False
        assert self.take_events() == [(EventFloodDetected, "", "garage", 10)]

        # half of the maximum: not normal yet
        self.now += 15
        self.receive(count=5)
        self.now += 10
        assert self.monitor.check() == False
        assert self.events == []
        self.now += 5
        self.receive(count=4)
        self.now += 6
        assert self.monitor.check() == True
        assert self.take_events() == [(EventFloodEnded, "", "garage", 19)]

    def test_checks_disabled(self):
        self.monitor.maxRepeatedErrors = 0
        self.monitor.maxSourceEvents = 0
        self.receive(Error, 50)
        assert self.monitor.check() == True
        assert self.monitor.monitorEventCount == 50
        assert self.events == []

    def test_setting_changed_during_an_alert(self):
        for sourceName in ("garage", ""):
            self.receive(Error, 10, sourceName=sourceName)
        assert self.monitor.check() == False
        assert self.monitor.monitorAlertCount == 4
        self.take_events()
        self.monitor.repeatedErrorPeriod = 5
        self.monitor.maxSourceEvents = 0
        assert self.monitor.check() == True
        assert {event.subEvent for event in self.events} == {"not watched anymore"}
        assert self.take_events() == [(RepeatedErrorEnded, "Error", "garage", 10), (RepeatedErrorEnded, "Error", "", 10),
                                      (EventFloodEnded, "", "garage", 10), (EventFloodEnded, "", "", 10)]

    def test_silent_source(self):
        assert self.monitor.watch_source("garage", 30) == True
        assert self.monitor.watch_source("garden") == True
        assert self.monitor.get_watched_sources() == {"garage": 30.0, "garden": 300.0}
        self.now += 20
        self.receive()
        self.now += 30
        assert self.monitor.check() == True
        self.now += 1
        assert self.monitor.check() == False
        assert self.monitor.check() == False
        assert self.take_events() == [(SilentSourceDetected, "", "garage", 0)]
        self.receive()
        assert self.monitor.check() == True
        assert self.take_events() == [(SilentSourceEnded, "", "garage", 0)]

    def test_source_not_watched_anymore(self):
        self.monitor.watch_source("garage", 30)
        self.now += 31
        assert self.monitor.check() == False
        assert self.monitor.unwatch_source("garage") == True
        assert self.monitor.unwatch_source("garage") == False
        assert self.monitor.check() == True
        assert self.take_events() == [(SilentSourceDetected, "", "garage", 0), (SilentSourceEnded, "", "garage", 0)]

    def test_bad_sources(self):
        for sourceName, maxSilence in [(None, 5), (5, 5), ("garage", 0), ("garage", "5"), ("garage", None)]:
            assert self.monitor.watch_source(sourceName, maxSilence) == False
        assert self.monitor.unwatch_source(None) == False
        assert self.monitor.get_watched_sources() == {}

    def test_untreated_errors(self):
        self.monitor.untreatedErrorDelay = 40
        first, second = Error(sourceName="garage", readOnly=False), HostUnreachable(sourceName="garden", readOnly=False)
        self.receive()
        assert self.monitor.receive_event(first) == True
        self.now += 40
        assert self.monitor.check() == True
        self.now += 1
        assert self.monitor.check() == False
        assert self.monitor.get_untreated_errors() == [first] and self.monitor.get_untreated_errors()[0] is first
        assert self.take_events() == [(UntreatedErrorDetected, "Error", "garage", 1)]

        # only one alert for all the errors
        self.monitor.receive_event(second)
        self.now += 41
        assert self.monitor.check() == False
        assert self.events == []
        assert first.treat() == True
        assert self.monitor.check() == False
        assert second.treat() == True
        assert self.monitor.check() == True
        assert self.take_events() == [(UntreatedErrorEnded, "", "", 0)]
        assert self.monitor._waitingErrors == {}

        # several names
        self.receive(Error)
        self.receive(HostUnreachable, sourceName="garden")
        self.now += 41
        assert self.monitor.check() == False
        assert self.take_events() == [(UntreatedErrorDetected, "", "", 2)]

        # not checked anymore
        self.monitor.untreatedErrorDelay = 0
        assert self.monitor.check() == True
        assert self.take_events() == [(UntreatedErrorEnded, "", "", 0)]

    def test_expired_and_forgotten_errors(self):
        self.monitor.untreatedErrorDelay = 40
        self.receive(Error, timeToLive=60)
        self.now += 41
        with mock.patch.object(Error, "isExpired", new_callable=mock.PropertyMock, return_value=True):
            assert self.monitor.get_untreated_errors() == []

        with mock.patch.object(eventMonitor, "MAX_UNTREATED_ERRORS", 2):
            errors = [Error(), Error(), Error()]
            for error in errors:
                self.monitor.receive_event(error)
        self.now += 41
        assert [error.uuid for error in self.monitor.get_untreated_errors()] == [error.uuid for error in errors[1:]]

    def test_reset_of_the_counts(self):
        self.receive(Error, 3)
        assert self.monitor.check() == False
        assert self.monitor.reset_counts() == True
        assert (self.monitor.monitorEventCount, self.monitor.monitorErrorCount) == (0, 0)
        assert self.monitor.get_event_counts() == self.monitor.get_source_counts() == {}
        assert self.monitor.monitorAlertCount == 1

    def test_error_in_a_check(self):
        self.receive(Error, 3)
        self.receive(count=10)
        with mock.patch.object(self.monitor, "check_repeated_errors", side_effect=ValueError("secret")):
            assert self.monitor.check() == False
        assert [type(event) for event in self.events] == [FailedCheckEvents, EventFloodDetected]
        assert self.events[0].subEvent == "ValueError"

    def test_locked_monitor(self):
        self.monitor.watch_source("garage", 30)
        self.monitor.lock()
        self.receive(Error, 3)
        assert self.monitor.check() == False
        assert self.take_events() == [(RepeatedErrorDetected, "Error", "garage", 3)]
        assert self.monitor.watch_source("garden") == False
        assert self.monitor.unwatch_source("garage") == False
        assert self.monitor.reset_counts() == False
        assert self.monitor.start() == False

    def test_start_and_stop(self):
        assert self.monitor.start() == True
        assert self.monitor.stop() == True
        assert [type(event) for event in self.events] == [EventMonitorStarted, EventMonitorStopped]

    def test_event_text_and_log_level(self):
        for event, text, level in [
            (RepeatedErrorDetected(alertEventName="Error", alertSourceName="garage", alertEventCount=5), "repeated error detected: Error, source: garage, events: 5", "WARNING"),
            (SilentSourceEnded(alertSourceName="garage", subEvent="not watched anymore"), "silent source ended: source: garage, not watched anymore", "INFO"),
            (UntreatedErrorEnded(), "untreated error ended", "INFO"),
            (EventMonitorStarted(), "event monitor started", "INFO"),
            (FailedCheckEvents(subEvent="ValueError"), "failed check events: ValueError", "ERROR")
        ]:
            assert self.monitor.get_event_text(event) == text
            assert self.monitor.get_event_log_level(event) == level, text

    def test_update(self):
        values = {name: values[1] for name, values in SETTING_VALUES.items()}
        assert self.monitor.update({**values, "monitorName": "other", "unknown": 1}) == True
        assert {name: getattr(self.monitor, name) for name in values} == values
        assert self.monitor.monitorName == "other"
        assert self.monitor.update({"unknown": 1}) == False
        assert self.monitor.update("bad") == False
        self.monitor.lock()
        assert self.monitor.update({"maxRepeatedErrors": 1}) == False

    def test_from_dict(self):
        source = EventMonitor(**{name: values[1] for name, values in SETTING_VALUES.items()}, readOnly=False)
        data = source.to_dict()
        assert self.monitor.from_dict(data) == True
        assert self.monitor.to_dict() == data

        self.receive(Error, 2)
        for name, (_, _, badValues) in SETTING_VALUES.items():
            assert self.monitor.from_dict({**data, name: badValues[0]}) == False
        assert self.monitor.from_dict({"id": 1}) == False
        assert self.monitor.from_dict(None) == False
        assert self.monitor.to_dict() == data

        # the errors received before the refusal are not forgotten
        self.receive(Error)
        assert self.monitor.check() == False

        self.monitor.lock()
        assert self.monitor.from_dict(data) == False

    def test_refusal_of_the_mother(self):
        with mock.patch.object(Monitor, "from_dict", return_value=False):
            assert self.monitor.from_dict(EventMonitor().to_dict()) == False
        assert self.monitor.maxRepeatedErrors == 3
        with mock.patch.object(Monitor, "to_dict", return_value=False):
            assert self.monitor.to_dict() == {}

    def test__str__(self):
        self.receive(Error)
        text = str(self.monitor)
        for line in ("maxRepeatedErrors: 3", "repeatedErrorPeriod: 100.0", "maxSourceEvents: 10", "sourceEventPeriod: 20.0", "untreatedErrorDelay: 0.0",
                     "monitorEventCount: 1", "monitorErrorCount: 1", "monitorAlertCount: 0", "monitorName: testMonitor"):
            assert line in text
        self.monitor._maxSourceEvents = None
        assert str(self.monitor) == NOT_CONFORM_TEXT
