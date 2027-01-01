"""extra import"""
import unittest

"""core imports"""
from classes.buses.eventBus import *
from tests.commons.testHelpers.testBuses import *

class Test_eventBus_s(BusTests, unittest.TestCase):
    """
        security testing class of the EventBus

            heritage:
                BusTests

            test list:
                no endless loop
                memory is limited
    """

    def test_security_no_endless_loop(self):
        # the worst case: on_event gives the events of the bus to the bus, and its subscriber always fails
        bus = EventBus(eventBusIsTraced=True, readOnly=False)
        calls = []

        def on_event(event):
            calls.append(event)
            bus.publish(event)

        bus.on_event = on_event
        bus.subscribe("broken", mock.Mock(side_effect=ValueError))
        self.start_bus(bus)
        bus.publish(Event())
        assert bus.stop() == True
        assert bus.busElementsCount == 1
        # subscriberAdded, started, dispatched, failed, stopped
        assert len(calls) == 5

    def test_security_memory_is_limited(self):
        bus = self.start_bus(EventBus(readOnly=False))

        with mock.patch("classes.buses.eventBus.MAX_BUS_EVENT_UUIDS", 50):
            for index in range(200):
                assert bus.publish(Event()) == True

        assert len(bus._receivedUuids) == 50
