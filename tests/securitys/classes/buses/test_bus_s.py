"""extra import"""
import unittest

"""core imports"""
from classes.buses.bus import *
from tests.commons.testHelpers.testBuses import *

class Test_bus_s(BusTests, unittest.TestCase):
    """
        security testing class of the Bus

            heritage:
                BusTests

            test list:
                crashed mods
                content is not in the events
                locked bus
    """

    def test_security_crashed_mods(self):
        class BrokenSubscriber(BusSubscriber):
            def is_element_wanted(self, element):
                raise RuntimeError("error of the mod")

        received = []
        bus = self.start_bus(Bus(readOnly=False))
        bus.on_event = mock.Mock(side_effect=RuntimeError)
        bus.add_subscriber(BrokenSubscriber(busSubscriberName="a", readOnly=False))
        bus.subscribe("b", mock.Mock(side_effect=RuntimeError))
        bus.subscribe("c", received.append)

        for index in range(10):
            assert bus.publish(MainClass()) == True

        assert bus.stop() == True
        assert len(received) == 10

    def test_security_content_is_not_in_the_events(self):
        bus = self.start_bus(RecordingBus(readOnly=False))
        bus.subscribe("broken", mock.Mock(side_effect=ValueError("the code is 4812")))
        bus.publish(MainClass(description="the code is 4812", extraData={"code": "4812"}))
        bus.stop()
        assert "BusSubscriberFailed" in self.get_events_names(bus)

        for event in bus.events:
            assert "4812" not in str(event)

    def test_security_locked_bus(self):
        received = []
        bus = self.start_bus(Bus(readOnly=False))
        bus.subscribe("a", received.append)
        bus.lock()
        assert bus.subscribe("spy", str) == bus.unsubscribe("a") == bus.stop() == bus.add_subscriber(BusSubscriber(busSubscriberName="spy", readOnly=False)) == False
        # a locked bus still works
        assert bus.publish(MainClass()) == True
        assert self.wait_until(lambda: len(received) == 1) == True
