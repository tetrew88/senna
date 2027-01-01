"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.graphics.elements.containers.measureHistoryCard import *
from tests.commons.commonElementTests_u import *
from tests.commons.testHelpers.testMeasureHistories import *

class Test_measureHistoryCard_u(MeasureHistoriesTests, CommonElementTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryCard

            heritage:
                MeasureHistoriesTests
                CommonElementTests_u

            test list (in addition to the inherited tests):
                program methods
                texts
                show a source
                show a place
                values
                choose the measure
                choose the period
                messages
                places
                columns
                refresh if needed
    """

    coreClass = MeasureHistoryCard
    values = {"cardTitle": "History"}

    def setUp(self):
        CommonElementTests_u.setUp(self)
        MeasureHistoriesTests.setUp(self)
        self.instance.set_history_manager(self.manager)

    def get_text(self, name: str):
        return self.instance.get_element(name).displayText

    def test_program_methods(self):
        assert [self.instance.set_history_manager(value) for value in [None, self.manager, "manager", MeasureHistoryCard()]] == [True, True, False, False]
        assert [self.instance.set_place_method(value) for value in [print, None, "print"]] == [True, True, False]

    def test_texts(self):
        assert [MeasureHistoryCard.get_measure_text(name) for name in ["humidity", "noise"]] == [MEASURE_HISTORY_WORDS["humidity"], "noise"]
        # the list received stays the one of the core
        MeasureHistoryCard.get_periods()[0]["value"] = 5
        assert MeasureHistoryCard.get_periods() == MEASURE_HISTORY_PERIODS

    def test_show_a_source(self):
        self.record(20)
        self.record(24, 60)
        assert self.instance.show_source("sensorId", "Capteur") == True
        assert self.instance.cardTitle == MEASURE_HISTORY_TEXTS["namedTitle"].format("Capteur")
        # only one measure: nothing to choose
        assert list(self.instance.get_elements()) == ["periods", "curve", "last", "minimum", "average", "maximum"]
        curve = self.instance.get_element("curve")
        assert ([point["value"] for point in curve.curvePoints], curve.curveUnit, round(curve.curveEnd - curve.curveStart)) == ([24, 20], "°C", 86400)
        assert self.instance.show_source("sensorId") == True
        assert (self.instance.cardTitle, self.instance.get_element("curve")) == (MEASURE_HISTORY_TEXTS["title"], curve)

        for values in [(5,), ("a", 5), (None,)]:
            assert self.instance.show_source(*values) == False

        assert self.coreClass().show_source("sensorId") == self.coreClass().refresh() == False

    def test_show_a_place(self):
        self.record(20)
        self.record(24, sourceId="other")
        assert self.instance.show_place("roomId", "Salon") == True
        assert [point["value"] for point in self.instance.get_element("curve").curvePoints] == [22]

    def test_values(self):
        self.record(20)
        self.record(24.126, 60)
        self.record(10, 3 * 1440)
        self.instance.show_source("sensorId")
        awaited = {"last": "20 °C", "minimum": "20 °C", "average": "22.06 °C", "maximum": "24.13 °C"}
        assert {name: self.get_text(name) for name in awaited} == {name: MEASURE_HISTORY_TEXTS[name].format(text) for name, text in awaited.items()}

        # the last value is never the average of a long period
        assert self.instance.choose_period(7 * 86400) == True
        assert (self.get_text("last"), self.get_text("minimum")) == (MEASURE_HISTORY_TEXTS["last"].format("20 °C"), MEASURE_HISTORY_TEXTS["minimum"].format("10 °C"))

    def test_choose_the_measure(self):
        for number, measureType in enumerate(["noise", "humidity", "temperature"]):
            self.record(number, measureType=measureType)

        self.instance.show_source("sensorId")
        choiceInput = self.instance.get_element("measures")
        # the measures known by the core first
        assert [choice["value"] for choice in choiceInput.inputChoices] == ["temperature", "humidity", "noise"]
        assert (choiceInput.choiceValue, self.instance.get_measure_type()) == ("temperature", "temperature")
        assert choiceInput.receive_change("humidity") == True
        assert (self.instance.get_measure_type(), self.instance.get_element("curve").curvePoints[0]["value"]) == ("humidity", 1)
        assert self.instance.choose_measure("unknown") == self.coreClass().choose_measure("humidity") == False

        # another source without humidity, then the first one again: the choice of the user stays
        self.record(5, sourceId="other")
        self.instance.show_source("other")
        assert (self.instance.get_measure_type(), self.instance.get_element("measures")) == ("temperature", None)
        self.instance.show_source("sensorId")
        assert self.instance.get_measure_type() == "humidity"

    def test_choose_the_period(self):
        self.instance.show_source("sensorId")
        assert self.instance.get_period() == MEASURE_HISTORY_PERIODS[0]["value"]
        assert self.instance.get_element("periods").receive_change(7 * 86400) == True
        assert (self.instance.get_period(), self.instance.get_element("periods").choiceValue) == (7 * 86400, 7 * 86400)
        assert self.instance.choose_period(5) == self.coreClass().choose_period(86400) == False

    def test_messages(self):
        # no manager, a history which can not be read, nothing measured, and nothing during the period
        for manager, message in [(None, "notAvailable"), (MeasureHistoryManager(readOnly=False), "notAvailable"), (self.manager, "noHistory")]:
            self.instance.set_history_manager(manager)
            self.instance.show_source("sensorId")
            assert self.instance.get_element("curve").inputText == MEASURE_HISTORY_TEXTS[message]
            assert self.get_text("last") == MEASURE_HISTORY_TEXTS["last"].format(MEASURE_HISTORY_TEXTS["unknown"])

        self.record(20, 3 * 1440)
        self.instance.refresh()
        assert self.instance.get_element("curve").inputText == MEASURE_HISTORY_TEXTS["noMeasure"]

    def test_places(self):
        placesCount = []
        self.instance.set_place_method(lambda: placesCount.append(1))
        self.record(20)
        self.instance.show_source("sensorId")
        self.instance.refresh()
        assert placesCount == [1]
        # one more line, for choose the measure
        self.record(50, measureType="humidity")
        self.instance.refresh()
        assert placesCount == [1, 1]

    def test_columns(self):
        assert [self.instance.get_columns_count(width) for width in [100, 330, 500, 1000]] == [1, 2, 2, 4]

    def test_refresh_if_needed(self):
        with mock.patch.object(self.instance, "show_elements") as showElements:
            # not shown
            self.instance.refresh_if_needed()
            window = QtTool.create_window("test", 600, 600)
            self.instance.create_widget(window)
            QtTool.show_widget(window)
            self.instance.refresh_if_needed()
            assert showElements.call_count == 1

            # a long period was read a short time ago
            self.instance._nextReadingTime = time.monotonic() + 60
            self.instance.refresh_if_needed()
            assert showElements.call_count == 1
            QtTool.close_widget(window)
