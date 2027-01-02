"""extra import"""
import unittest

"""core imports"""
from classes.buses.busManager import *
from classes.events.errors.error import Error
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testBuses import *

class Test_busManager_u(BusTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the BusManager

            heritage:
                BusTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                create core manager
                add and remove bus
                start and stop
                publish
                subscribe
                events
                str
    """

    coreClass = BusManager

    def setUp(self):
        self.instance = BusManager(id=1, readOnly=False)
        self.instance.events = []
        self.instance.on_event = self.instance.events.append
        self.addCleanup(self.end_bus, self.instance)

    def test_creation(self):
        assert BusManager().isConform == True
        assert (BusManager().busesNames, BusManager().busesCount) == ([], 0)

        with self.assertRaises(TypeError):
            BusManager(id="bad")

        for name in ("busesNames", "busesCount"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, None)

    def test_create_core_manager(self):
        manager = RecordingBusManager.create_core_manager()
        assert type(manager) is RecordingBusManager
        assert manager.busesNames == sorted(CORE_BUSES_CLASSES)
        assert manager.get_bus("users").busClassesNames == ["UserEvent", "UserRightEvent", "ShortcutEvent"]

    def test_add_and_remove_bus(self):
        bus = EventBus(busName="b", readOnly=False)
        assert self.instance.add_bus(bus) == self.instance.add_bus(Bus(busName="a")) == True
        assert (self.instance.busesNames, self.instance.busesCount) == (["a", "b"], 2)
        assert self.instance.get_bus("b") is bus
        assert self.instance.get_bus("c") is self.instance.get_bus([]) is None
        assert self.instance.add_bus(Bus(busName="a")) == self.instance.add_bus(Bus()) == self.instance.add_bus("bad") == False

        bus.start()
        assert self.instance.remove_bus("b") == self.instance.remove_bus("a") == True
        assert bus.busIsRunning == False
        assert self.instance.remove_bus("b") == False
        assert self.get_events_names(self.instance) == ["BusRegistered"] * 2 + ["FailedRegisterBus"] * 3 + ["BusStarted", "BusStopped", "BusUnregistered", "BusUnregistered", "FailedUnregisterBus"]

        # a removed bus does not give its events to the manager anymore
        bus.start()
        bus.stop()
        assert type(self.instance.events[-1]).__name__ == "FailedUnregisterBus"

        self.instance.lock()
        assert self.instance.add_bus(bus) == self.instance.remove_bus("b") == False
        assert self.instance.events[-1].subEvent == BUS_LOCKED

    def test_start_and_stop(self):
        assert BusManager().start() == BusManager().stop() == False
        bus = EventBus(busName="events", readOnly=False)
        self.instance.add_bus(bus)
        assert self.instance.start() == self.instance.start() == True
        assert bus.busIsRunning == True
        assert self.instance.stop() == self.instance.stop() == True
        assert bus.busIsRunning == False

        # a locked bus does not prevent the other ones
        self.instance.add_bus(Bus(busName="a"))
        assert self.instance.start() == False
        assert bus.busIsRunning == True
        bus.lock()
        assert self.instance.stop() == False
        bus.unlock()

    def test_publish(self):
        self.instance.add_bus(EventBus(busName="events", readOnly=False))
        self.instance.add_bus(EventBus(busName="errors", busClassesNames=["Error"], readOnly=False))
        assert self.instance.publish(Event()) == []
        self.instance.start()
        assert self.instance.publish(Event()) == ["events"]
        assert self.instance.publish(Error()) == ["errors", "events"]
        assert self.instance.publish("bad") == []

    def test_subscribe(self):
        received = []
        self.instance.add_bus(EventBus(busName="events", readOnly=False))
        self.instance.start()
        assert self.instance.subscribe("events", "a", received.append, [Event], ["kitchen"], 5) == True
        self.instance.publish(Event(sourceName="kitchen"))
        assert self.wait_until(lambda: len(received) == 1) == True
        assert self.instance.unsubscribe("events", "a") == True
        assert self.instance.unsubscribe("events", "a") == False

        assert self.instance.subscribe("unknown", "a", str) == self.instance.unsubscribe("unknown", "a") == False
        assert [(type(event).__name__, event.busSubscriberName, event.subEvent) for event in self.instance.events[-2:]] == [
            ("FailedAddBusSubscriber", "a", BUS_UNKNOWN_NAME), ("FailedRemoveBusSubscriber", "a", BUS_UNKNOWN_NAME)]

    def test_events(self):
        answers = []
        # by default, nothing is done
        assert BusManager().emit_manager_event("registered") == True
        self.instance.on_event = lambda event: answers.append(self.instance.emit_manager_event("registered"))
        assert self.instance.emit_manager_event("registered") == True
        assert answers == [False]
        self.instance.on_event = mock.Mock(side_effect=ValueError)
        assert self.instance.emit_manager_event("registered") == False

    def test_str(self):
        self.instance.add_bus(Bus(busName="users"))
        assert "busesNames: ['users']" in str(self.instance)
        self.instance._id = None
        assert str(self.instance) == NOT_CONFORM_TEXT
