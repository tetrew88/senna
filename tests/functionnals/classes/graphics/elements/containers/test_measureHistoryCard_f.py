"""extra import"""
import threading
import unittest
from unittest import mock

"""core imports"""
from classes.graphics.elements.containers.measureHistoryCard import *
from tests.commons.commonElementTests_f import *
from tests.commons.testHelpers.testMeasureHistories import *

class Test_measureHistoryCard_f(MeasureHistoriesTests, CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryCard

            heritage:
                MeasureHistoriesTests
                CommonElementTests_f

            test list (in addition to the inherited tests):
                window of all the sizes
                new measures
                another thread
    """

    coreClass = MeasureHistoryCard
    values = {"cardTitle": "History"}

    def setUp(self):
        CommonElementTests_f.setUp(self)
        MeasureHistoriesTests.setUp(self)
        self.instance.set_history_manager(self.manager)

    def open_window(self):
        """
            method used for show the card of a room in a window
        """
        for number in range(20):
            self.record(20 + number % 3, number * 10)
            self.record(50 + number % 3, number * 10, measureType="humidity")

        window = GraphicElement.get_element_class("GraphicWindow")(windowTitle="House", windowWidth=700, windowHeight=600, containerColumns=2, readOnly=False)
        self.instance.set_place_method(window.place_elements)
        self.addCleanup(window.close)
        window.add_element(self.instance)
        window.open()
        assert self.instance.show_place("roomId", "Salon") == True
        QtTool.refresh_application()

        return window

    def test_scenario_sizes(self):
        window = self.open_window()

        for width in [700, 350, 780]:
            window.get_widget().resize(width, 600)
            QtTool.refresh_application()

            # all the elements are in the card, without covering each other
            places = [element.get_widget().geometry() for element in self.instance.get_elements().values()]

            for number, place in enumerate(places):
                assert place.bottom() <= self.instance.get_widget().height() and place.right() <= self.instance.get_widget().width()
                assert all(place.intersects(otherPlace) == False for otherPlace in places[number + 1:])

    def test_scenario_new_measures(self):
        with mock.patch("classes.graphics.elements.containers.measureHistoryCard.MEASURE_HISTORY_CARD_INTERVAL", 0.01):
            self.open_window()
            curve = self.instance.get_element("curve")
            self.instance._nextReadingTime = 0
            self.record(35)
            assert self.wait_for(lambda: curve.curvePoints[-1]["maximum"] == 35) == True

    def test_scenario_other_thread(self):
        self.open_window()
        thread = threading.Thread(target=lambda: self.instance.show_source("sensorId", "Capteur"))
        thread.start()
        thread.join()
        assert self.wait_for(lambda: self.instance.cardTitle == MEASURE_HISTORY_TEXTS["namedTitle"].format("Capteur")) == True
