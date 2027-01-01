"""extra import"""
import unittest

"""core imports"""
from classes.buses.bus import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testBuses import *

class Test_bus_u(BusAttributesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Bus

            heritage:
                BusAttributesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                get classes names
                start and stop
                stop too long
                start with bad subscriber
                publish
                publish with failed mods
                reports
                subscribers
                add subscriber
                events
    """

    coreClass = Bus
    motherClass = MainClass
    goodValues = {"busName": ("users", "other"), "busClassesNames": (["User"], [])}
    badValues = {"busName": [1, None], "busClassesNames": ["User", [""], [1]]}
    readOnlyNames = ("busIsRunning", "busSubscribersNames", "busSubscribersCount", "busElementsCount")
    corruptedNames = ("_busName", "_busClassesNames")

    def setUp(self):
        self.instance = Bus(busName="users", id=1, readOnly=False)
        self.instance.events = []
        self.instance.on_event = self.instance.events.append
        self.addCleanup(self.end_bus, self.instance)

    def test_get_classes_names(self):
        assert Bus.get_classes_names(None) == []
        assert Bus.get_classes_names([MainClass, "User"]) == ["MainClass", "User"]

    def test_start_and_stop(self):
        assert Bus().start() == Bus().stop() == False
        assert self.instance.stop() == False
        assert self.instance.events[-1].subEvent == BUS_NOT_STARTED
        assert self.instance.publish(MainClass()) == False

        self.instance.subscribe("a", str)
        assert self.instance.start() == True
        assert self.instance.busIsRunning == True
        assert self.instance.start() == False
        assert self.instance.events[-1].subEvent == BUS_ALREADY_STARTED

        for timeout in ("bad", -1):
            assert self.instance.stop(timeout) == False
            assert self.instance.events[-1].subEvent == BUS_BAD_TIMEOUT

        assert self.instance.stop() == True
        assert self.instance.busIsRunning == False
        assert self.get_events_names(self.instance) == ["FailedStopBus", "BusSubscriberAdded", "BusStarted", "FailedStartBus", "FailedStopBus", "FailedStopBus", "BusStopped"]

    def test_stop_too_long(self):
        handler, entered, release, received = self.create_blocked_handler()
        self.instance.subscribe("slow", handler)
        self.instance.start()
        self.instance.publish(MainClass())
        assert entered.wait(10) == True
        assert self.instance.stop(0) == False
        assert self.instance.events[-1].subEvent == BUS_TOO_LONG
        assert self.instance.busIsRunning == True
        assert self.instance.start() == False
        assert self.instance.events[-1].subEvent == BUS_WORK_IN_PROGRESS
        release.set()
        assert self.instance.stop() == True

    def test_start_with_bad_subscriber(self):
        self.instance.subscribe("a", str)
        self.instance.subscribe("b", str)
        self.instance.get_subscriber("b").lock()
        assert self.instance.start() == False
        assert self.instance.events[-1].subEvent == BUS_BAD_SUBSCRIBER
        # the first one ends too
        assert self.wait_until(lambda: self.instance.busIsRunning == False) == True

    def test_publish(self):
        received = []
        self.instance.busClassesNames = ["BusSubscriber"]
        self.instance.subscribe("all", received.append)
        self.instance.subscribe("nothing", received.append, [Event])
        self.instance.start()
        element = BusSubscriber()
        assert self.instance.publish(element) == True
        assert self.instance.publish(MainClass()) == self.instance.publish("bad") == False
        self.instance.stop()
        assert received[0] is element
        assert len(received) == self.instance.busElementsCount == 1

    def test_publish_with_failed_mods(self):
        received = []
        self.instance.subscribe("a", received.append)
        self.instance.subscribe("b", received.append)
        self.instance.start()

        with mock.patch.object(self.instance, "is_element_accepted", side_effect=ValueError):
            assert self.instance.publish(MainClass()) == False

        # the choice of a subscriber fails: the other one receives the element
        self.instance.get_subscriber("a").is_element_wanted = mock.Mock(side_effect=ValueError)
        assert self.instance.publish(MainClass()) == True
        assert (type(self.instance.events[-1]).__name__, self.instance.events[-1].subEvent, self.instance.events[-1].busSubscriberName) == ("BusSubscriberFailed", "ValueError", "a")
        self.instance.stop()
        assert len(received) == 1

    def test_reports(self):
        handler, entered, release, received = self.create_blocked_handler()
        self.instance.subscribe("slow", handler, maxWaitingElements=1)
        self.instance.subscribe("broken", mock.Mock(side_effect=ValueError))
        self.instance.start()
        self.instance.publish(MainClass())
        assert entered.wait(10) == True
        self.instance.publish(MainClass())
        self.instance.publish(MainClass())
        assert self.wait_until(lambda: self.instance.get_subscriber("broken").busSubscriberFailedCount == 3) == True
        release.set()
        self.instance.stop()
        names = self.get_events_names(self.instance)
        assert (names.count("BusSubscriberFailed"), names.count("BusSubscriberOverloaded")) == (3, 1)

    def test_subscribers(self):
        assert self.instance.subscribe("b", str) == self.instance.subscribe("a", str) == True
        assert self.instance.busSubscribersNames == ["a", "b"]
        assert self.instance.busSubscribersCount == len(self.instance.get_subscribers()) == 2
        assert self.instance.get_subscriber("a").busSubscriberHandler is str
        assert self.instance.get_subscriber("c") is self.instance.get_subscriber([]) is None

        for arguments in (("a", str), ("c", "bad"), ("", str), (1, str), ("c", str, [1]), ("c", str, 1), ("c", str, None, None, 0)):
            assert self.instance.subscribe(*arguments) == False
            assert type(self.instance.events[-1]).__name__ == "FailedAddBusSubscriber"

        assert self.instance.unsubscribe("a") == True
        assert self.instance.events[-1].busSubscriberName == "a"
        assert self.instance.unsubscribe("a") == self.instance.unsubscribe(None) == False
        assert self.instance.events[-1].subEvent == BUS_UNKNOWN_NAME

        self.instance.lock()
        assert self.instance.subscribe("c", str) == self.instance.unsubscribe("b") == False
        assert self.instance.events[-1].subEvent == BUS_LOCKED
        assert self.instance.busSubscribersNames == ["b"]

    def test_add_subscriber(self):
        subscriber = BusSubscriber(busSubscriberName="a", readOnly=False)
        assert self.instance.add_subscriber("bad") == self.instance.add_subscriber(BusSubscriber(busSubscriberName="a")) == False
        self.instance.start()
        assert self.instance.add_subscriber(subscriber) == True
        assert subscriber.busSubscriberIsRunning == True
        # a subscriber belongs to only one bus
        assert Bus(readOnly=False).add_subscriber(subscriber) == False

        other = BusSubscriber(busSubscriberName="b", readOnly=False)
        other.start = mock.Mock(return_value=False)
        assert self.instance.add_subscriber(other) == False
        assert self.instance.busSubscribersNames == ["a"]

    def test_events(self):
        received = []
        assert self.instance.set_event_receiver("bad") == False
        assert self.instance.set_event_receiver(received.append) == True

        for operation, eventClass in self.instance.get_event_classes().items():
            assert self.instance.emit_bus_event(operation, "testSubEvent", "lights") == True
            event = self.instance.events[-1]
            assert type(event) is eventClass
            assert received[-1] is event
            assert (event.subEvent, event.busSubscriberName, event.targetBusName) == ("testSubEvent", "lights", "users")

        self.instance.set_event_receiver(mock.Mock(side_effect=ValueError))
        assert self.instance.emit_bus_event("started") == False
        assert self.instance.set_event_receiver(None) == True

        # an event created by on_event is not given to it
        self.instance.on_event = lambda event: received.append(self.instance.emit_bus_event("started"))
        assert self.instance.emit_bus_event("started") == True
        assert received[-1] == False

        self.instance.on_event = mock.Mock(side_effect=ValueError)
        assert self.instance.emit_bus_event("started") == False

        # by default, nothing is done
        assert Bus().emit_bus_event("started") == True
