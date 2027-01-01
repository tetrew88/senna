"""extra import"""
import unittest

"""core imports"""
from classes.buses.eventBus import *
from classes.events.busEvents.busOperationEvents.busStarted import BusStarted
from classes.events.classEvents.classEvent import ClassEvent
from classes.events.errors.error import Error
from classes.events.errors.busErrors.busOperationErrors.failedStartBus import FailedStartBus
from classes.events.errors.eventErrors.eventRoutingErrors.eventHandlerFailed import EventHandlerFailed
from classes.events.errors.eventErrors.eventRoutingErrors.failedDispatchEvent import FailedDispatchEvent
from classes.events.errors.eventErrors.eventRoutingErrors.failedRouteEvent import FailedRouteEvent
from classes.events.eventEvents.eventRoutingEvents.eventDispatched import EventDispatched
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testBuses import *

class Test_eventBus_u(BusAttributesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the EventBus

            heritage:
                BusAttributesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                accepted elements
                event received twice
                received events limit
                problems
                trace
    """

    coreClass = EventBus
    motherClass = Bus
    goodValues = {"eventBusIsTraced": (True, False)}
    badValues = {"eventBusIsTraced": [1, None]}
    readOnlyNames = ()
    corruptedNames = ("_eventBusIsTraced", "_busName")

    def setUp(self):
        self.instance = EventBus(busName="events", id=1, readOnly=False)
        self.instance.events = []
        self.instance.on_event = self.instance.events.append
        self.addCleanup(self.end_bus, self.instance)

    def test_accepted_elements(self):
        for event in (Event(), Error(), ClassEvent()):
            assert self.instance.is_element_accepted(event) == True

        for element in (MainClass(), EventDispatched(), EventHandlerFailed(), BusStarted(), FailedStartBus(), "bad"):
            assert self.instance.is_element_accepted(element) == False

        self.instance.busClassesNames = ["Error"]
        assert self.instance.is_element_accepted(Event()) == False
        assert self.instance.is_element_accepted(Error()) == True

    def test_event_received_twice(self):
        received = []
        event = Event()
        self.instance.subscribe("a", received.append)
        self.instance.start()
        assert self.instance.is_event_received(event) == False
        assert self.instance.publish(event) == True
        assert self.instance.is_event_received(event) == True
        assert self.instance.publish(event) == False
        self.instance.stop()
        assert len(received) == self.instance.busElementsCount == 1

    def test_received_events_limit(self):
        with mock.patch("classes.buses.eventBus.MAX_BUS_EVENT_UUIDS", 2):
            events = [Event() for index in range(3)]
            for event in events:
                assert self.instance.register_element(event) == True

        assert [self.instance.is_event_received(event) for event in events] == [False, True, True]

    def test_problems(self):
        handler, entered, release, received = self.create_blocked_handler()
        event = Event(event="lamp on", eventCode=7)
        self.instance.subscribe("slow", handler, maxWaitingElements=1)
        self.instance.subscribe("broken", mock.Mock(side_effect=ValueError))
        self.instance.start()
        self.instance.publish(event)
        assert entered.wait(10) == True
        assert self.wait_until(lambda: self.instance.get_subscriber("broken").busSubscriberIsRunning and "EventHandlerFailed" in self.get_events_names(self.instance)) == True
        failure = [event for event in self.instance.events if type(event) is EventHandlerFailed][0]
        assert (failure.busName, failure.handlerName, failure.routingReason, failure.targetEventName, failure.targetEventCode) == ("events", "broken", "ValueError", "lamp on", 7)

        self.instance.unsubscribe("broken")
        self.instance.publish(Event())
        self.instance.publish(Event())
        assert type(self.instance.events[-1]) is FailedDispatchEvent
        assert self.instance.events[-1].routingReason == BUS_TOO_MANY_ELEMENTS

        self.instance.get_subscriber("slow").is_element_wanted = mock.Mock(side_effect=KeyError)
        self.instance.publish(Event())
        assert type(self.instance.events[-1]) is FailedRouteEvent

    def test_trace(self):
        self.instance.subscribe("a", str, [Event])
        self.instance.subscribe("b", str, [Error])
        self.instance.start()
        self.instance.publish(Event())
        self.instance.stop()
        # not traced: only the events of the bus itself
        assert self.get_events_names(self.instance) == ["BusSubscriberAdded", "BusSubscriberAdded", "BusStarted", "BusStopped"]

        self.instance.eventBusIsTraced = True
        self.instance.start()
        self.instance.events.clear()
        self.instance.publish(Event())
        assert self.wait_until(lambda: len(self.instance.events) == 3) == True
        assert sorted(self.get_events_names(self.instance)) == ["EventDispatched", "EventFiltered", "EventRouted"]

        self.instance.unsubscribe("a")
        self.instance.events.clear()
        self.instance.publish(Event())
        assert self.get_events_names(self.instance) == ["EventDispatched", "EventFiltered", "EventIgnored"]
