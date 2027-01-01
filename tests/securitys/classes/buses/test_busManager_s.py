"""extra import"""
import unittest

"""core imports"""
from classes.buses.busManager import *
from tests.commons.testHelpers.testBuses import *

class Test_busManager_s(BusTests, unittest.TestCase):
    """
        security testing class of the BusManager

            heritage:
                BusTests

            test list:
                crashed mod
                buses which follow each other
                locked manager
    """

    def test_security_crashed_mod(self):
        received = []
        manager = BusManager(readOnly=False)
        self.addCleanup(self.end_bus, manager)
        manager.on_event = mock.Mock(side_effect=RuntimeError)
        assert manager.add_bus(EventBus(busName="events", readOnly=False)) == True
        assert manager.subscribe("events", "a", received.append) == manager.start() == True
        assert manager.publish(Event()) == ["events"]
        assert manager.stop() == True
        assert len(received) == 1

    def test_security_buses_which_follow_each_other(self):
        # two threads, each on_event uses the other bus: nobody waits without end
        first = EventBus(busName="first", readOnly=False)
        second = EventBus(busName="second", readOnly=False)
        manager = BusManager(readOnly=False)
        self.addCleanup(self.end_bus, manager)
        manager.add_bus(first)
        manager.add_bus(second)
        manager.on_event = lambda event: (first.get_subscribers(), second.get_subscribers())
        first.on_event = lambda event: second.emit_bus_event("started")
        second.on_event = lambda event: first.emit_bus_event("started")
        threads = [threading.Thread(target=lambda bus=bus: [bus.emit_bus_event("stopped") for index in range(50)], daemon=True) for bus in (first, second)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(20)
            assert thread.is_alive() == False

    def test_security_locked_manager(self):
        manager = BusManager()
        assert manager.add_bus(EventBus(busName="spy")) == manager.start() == False
        assert manager.busesNames == []
