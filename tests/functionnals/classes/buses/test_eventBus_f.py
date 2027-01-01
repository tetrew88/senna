"""extra import"""
import unittest

"""core imports"""
from classes.buses.eventBus import *
from classes.events.errors.error import Error
from classes.monitors.eventMonitor import *
from tests.commons.testHelpers.testBuses import *

class Test_eventBus_f(BusTests, unittest.TestCase):
    """
        functional testing class of the EventBus

            heritage:
                BusTests

            test scenarios:
                monitors and event monitor
                same event from two classes
                treated error
    """

    def test_scenario_monitors_and_event_monitor(self):
        bus = self.start_bus(EventBus(busName="events", readOnly=False))

        class FollowedMonitor(Monitor):
            def on_event(self, event):
                bus.publish(event)

        eventMonitor = EventMonitor(monitorName="events", readOnly=False)
        names = []
        bus.subscribe("monitor", eventMonitor.receive_event)
        bus.subscribe("names", lambda event: names.append(type(event).__name__), ["MonitorEvent"])

        monitor = FollowedMonitor(monitorName="garage", monitorInterval=60, readOnly=False)
        assert monitor.start() == monitor.stop() == True
        assert bus.stop() == True
        assert names == ["MonitorStarted", "MonitorStopped"]
        assert eventMonitor.monitorEventCount == 2

    def test_scenario_same_event_from_two_classes(self):
        received = []
        event = Event()
        bus = self.start_bus(EventBus(readOnly=False))
        bus.subscribe("all", received.append)
        assert [bus.publish(event), bus.publish(event)] == [True, False]
        bus.stop()
        assert received == [event]

    def test_scenario_treated_error(self):
        error = Error(readOnly=False)
        bus = self.start_bus(EventBus(readOnly=False))
        bus.subscribe("repair", lambda event: event.treat(), ["Error"])
        bus.publish(error)
        bus.stop()
        # the same error is given, not a copy: the class which created it sees that it is treated
        assert error.processed == True
