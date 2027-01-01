"""extra import"""
import unittest

"""core imports"""
from classes.buses.busSubscriber import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testBuses import *

class Test_busSubscriber_u(BusAttributesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the BusSubscriber

            heritage:
                BusAttributesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                have class
                is element wanted
                set handler
                start and stop
                start without thread
                priority
                overload
                failure
                failed report
                stop too long
                stop without finish
                stop by itself
    """

    coreClass = BusSubscriber
    motherClass = MainClass
    goodValues = {
        "busSubscriberName": ("lights", "other"),
        "busSubscriberClassesNames": (["Event"], []),
        "busSubscriberSourcesNames": (["kitchen"], []),
        "busSubscriberMaxWaitingElements": (1, BUS_WAITING_ELEMENTS_LIMIT)
    }
    badValues = {
        "busSubscriberName": [1, None],
        "busSubscriberClassesNames": ["Event", [""], [1]],
        "busSubscriberSourcesNames": ["kitchen", [""], [1]],
        "busSubscriberMaxWaitingElements": [0, True, "1", BUS_WAITING_ELEMENTS_LIMIT + 1]
    }
    readOnlyNames = ("busSubscriberHandler", "busSubscriberIsRunning", "busSubscriberIsOverloaded", "busSubscriberWaitingCount",
                     "busSubscriberHandledCount", "busSubscriberFailedCount", "busSubscriberLostCount", "busSubscriberLastFailure")
    corruptedNames = ("_busSubscriberName", "_busSubscriberClassesNames", "_busSubscriberSourcesNames", "_busSubscriberMaxWaitingElements")

    def setUp(self):
        self.instance = BusSubscriber(busSubscriberName="lights", busSubscriberClassesNames=["MainClass"], id=1, readOnly=False)
        self.addCleanup(self.instance.stop, 1)

    def test_have_class(self):
        assert BusSubscriber.have_class(self.instance, ["BusSubscriber"]) == True
        assert BusSubscriber.have_class(self.instance, ["Other", "MainClass"]) == True
        assert BusSubscriber.have_class(self.instance, ["Other"]) == BusSubscriber.have_class(self.instance, []) == False

    def test_is_element_wanted(self):
        element = MainClass(sourceName="kitchen")
        assert BusSubscriber().is_element_wanted(element) == True
        assert BusSubscriber(busSubscriberClassesNames=["MainClass"], busSubscriberSourcesNames=["kitchen"]).is_element_wanted(element) == True
        assert BusSubscriber(busSubscriberClassesNames=["Event"]).is_element_wanted(element) == False
        assert BusSubscriber(busSubscriberSourcesNames=["garage"]).is_element_wanted(element) == False

    def test_set_handler(self):
        received = []
        # without function, nothing is done
        self.instance.on_element("a")
        assert self.instance.set_handler("bad") == BusSubscriber().set_handler(received.append) == False
        assert self.instance.set_handler(received.append) == True
        self.instance.on_element("b")
        assert received == ["b"]

    def test_start_and_stop(self):
        assert self.instance.stop() == True
        assert self.instance.receive_element(MainClass()) == False
        assert BusSubscriber().start() == False
        assert self.instance.start() == True
        assert self.instance.start() == False
        assert self.instance.busSubscriberIsRunning == True
        assert self.instance.stop() == True
        assert self.instance.busSubscriberIsRunning == False

        # it can be started again
        assert self.instance.start() == True
        assert self.instance.receive_element(MainClass()) == True
        assert self.instance.stop() == True
        assert self.instance.busSubscriberHandledCount == 1

    def test_start_without_thread(self):
        with mock.patch.object(threading.Thread, "start", side_effect=RuntimeError):
            assert self.instance.start() == False

        assert self.instance.busSubscriberIsRunning == False
        assert self.instance.receive_element(MainClass()) == False

    def test_priority(self):
        handler, entered, release, received = self.create_blocked_handler()
        self.instance.set_handler(handler)
        self.instance.start()
        self.instance.receive_element(MainClass(id=1))
        assert entered.wait(10) == True

        for id, priority in ((2, 0), (3, 3), (4, 0), (5, 3)):
            self.instance.receive_element(MainClass(id=id, priority=priority))

        assert self.instance.busSubscriberWaitingCount == 4
        release.set()
        assert self.instance.stop() == True
        assert [element.id for element in received] == [1, 3, 5, 2, 4]

    def test_overload(self):
        reports = []
        handler, entered, release, received = self.create_blocked_handler()
        self.instance.busSubscriberMaxWaitingElements = 2
        self.instance.set_handler(handler)
        self.instance.start(lambda operation, subscriber, element, reason: reports.append((operation, reason)))
        self.instance.receive_element(MainClass())
        assert entered.wait(10) == True

        assert [self.instance.receive_element(MainClass()) for index in range(5)] == [True, True, False, False, False]
        assert (self.instance.busSubscriberLostCount, self.instance.busSubscriberIsOverloaded) == (3, True)
        # only one report for the three lost elements
        assert reports == [("lost", BUS_TOO_MANY_ELEMENTS)]

        release.set()
        assert self.wait_until(lambda: self.instance.busSubscriberHandledCount == 3) == True
        assert self.instance.busSubscriberIsOverloaded == False
        assert reports[1:] == [("handled", "")] * 3

    def test_failure(self):
        reports = []
        self.instance.set_handler(mock.Mock(side_effect=ValueError("private text")))
        self.instance.start(lambda operation, subscriber, element, reason: reports.append((operation, subscriber, reason)))
        self.instance.receive_element(MainClass())
        assert self.instance.stop() == True
        assert (self.instance.busSubscriberFailedCount, self.instance.busSubscriberLastFailure) == (1, "ValueError")
        assert reports == [("failed", self.instance, "ValueError")]

    def test_failed_report(self):
        self.instance.start(mock.Mock(side_effect=ValueError))
        self.instance.receive_element(MainClass())
        self.instance.receive_element(MainClass())
        assert self.instance.stop() == True
        assert self.instance.busSubscriberHandledCount == 2

    def test_stop_too_long(self):
        handler, entered, release, received = self.create_blocked_handler()
        self.instance.set_handler(handler)
        self.instance.start()
        self.instance.receive_element(MainClass())
        assert entered.wait(10) == True
        self.instance.receive_element(MainClass())
        assert self.instance.stop(0.01) == False
        assert (self.instance.busSubscriberLostCount, self.instance.busSubscriberWaitingCount) == (1, 0)
        release.set()
        assert self.instance.stop() == True
        assert len(received) == 1

    def test_stop_without_finish(self):
        handler, entered, release, received = self.create_blocked_handler()
        self.instance.set_handler(handler)
        self.instance.start()
        self.instance.receive_element(MainClass())
        assert entered.wait(10) == True
        self.instance.receive_element(MainClass())
        threading.Timer(0.05, release.set).start()
        assert self.instance.stop(10, finishElements=False) == True
        assert len(received) == self.instance.busSubscriberLostCount == 1

    def test_stop_by_itself(self):
        answers = []
        self.instance.set_handler(lambda element: answers.append(self.instance.stop()))
        self.instance.start()
        self.instance.receive_element(MainClass())
        assert self.wait_until(lambda: self.instance.busSubscriberIsRunning == False) == True
        assert answers == [True]
