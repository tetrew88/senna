"""extra import"""
import unittest

"""core imports"""
from classes.buses.busSubscriber import *
from classes.buses.bus import *
from tests.commons.testHelpers.testBuses import *

class Test_busSubscriber_f(BusTests, unittest.TestCase):
    """
        functional testing class of the BusSubscriber

            heritage:
                BusTests

            test scenarios:
                mod which chooses its elements
                saved settings
    """

    def test_scenario_mod_which_chooses_its_elements(self):
        class HotSubscriber(BusSubscriber):
            def __init__(self, *arguments, **attributes):
                BusSubscriber.__init__(self, *arguments, **attributes)
                self.levels = []

            def is_element_wanted(self, element):
                return BusSubscriber.is_element_wanted(self, element) and element.eventLevel >= 2

            def on_element(self, element):
                self.levels.append(element.eventLevel)

        subscriber = HotSubscriber(busSubscriberName="hot", busSubscriberClassesNames=["Event"], readOnly=False)
        bus = self.start_bus(Bus(readOnly=False))
        assert bus.add_subscriber(subscriber) == True

        for element in (Event(eventLevel=1), Event(eventLevel=2), MainClass(), Event(eventLevel=3)):
            assert bus.publish(element) == True

        assert bus.stop() == True
        assert subscriber.levels == [2, 3]

    def test_scenario_saved_settings(self):
        received = []
        saved = BusSubscriber(busSubscriberName="lights", busSubscriberSourcesNames=["kitchen"], readOnly=False).to_json()
        subscriber = BusSubscriber.__init_from_json__(saved)
        assert subscriber.busSubscriberHandler is None
        subscriber.set_handler(received.append)
        bus = self.start_bus(Bus(readOnly=False))
        bus.add_subscriber(subscriber)
        bus.publish(MainClass(sourceName="kitchen"))
        bus.publish(MainClass(sourceName="garage"))
        bus.stop()
        assert [element.sourceName for element in received] == ["kitchen"]
