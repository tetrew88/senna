"""extra import"""
import unittest

"""core imports"""
from classes.buses.busSubscriber import *
from tests.commons.testHelpers.testBuses import *

class Test_busSubscriber_s(BusTests, unittest.TestCase):
    """
        security testing class of the BusSubscriber

            heritage:
                BusTests

            test list:
                memory is limited
                text of an exception is not kept
                locked class
    """

    def test_security_memory_is_limited(self):
        handler, entered, release, received = self.create_blocked_handler()
        subscriber = BusSubscriber(busSubscriberMaxWaitingElements=10, readOnly=False)
        subscriber.set_handler(handler)
        subscriber.start()
        self.addCleanup(subscriber.stop, 1)
        element = MainClass()

        for index in range(1000):
            subscriber.receive_element(element)

        assert subscriber.busSubscriberWaitingCount == 10
        assert subscriber.busSubscriberLostCount >= 989

    def test_security_text_of_an_exception_is_not_kept(self):
        subscriber = BusSubscriber(readOnly=False)
        subscriber.set_handler(mock.Mock(side_effect=ValueError("the code is 4812")))
        subscriber.start()
        subscriber.receive_element(MainClass())
        subscriber.stop()
        assert subscriber.busSubscriberLastFailure == "ValueError"
        assert "4812" not in str(subscriber) + subscriber.to_json()

    def test_security_locked_class(self):
        subscriber = BusSubscriber()
        assert subscriber.start() == subscriber.set_handler(str) == False
