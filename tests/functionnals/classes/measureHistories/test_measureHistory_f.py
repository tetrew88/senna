"""extra import"""
import unittest

"""core imports"""
from classes.measureHistories.measureHistory import *
from tests.commons.testHelpers.testMeasureHistories import *

class Test_measureHistory_f(MeasureHistoriesTests, unittest.TestCase):
    """
        functional testing class of the MeasureHistory

            heritage:
                MeasureHistoriesTests

            test scenarios:
                1. a program reads the history of a sensor and sends it to another program
                2. a program changes the history that it received: the saved one does not change
    """

    def test_functional_transmission(self):
        for measure, minutes in [(18, 60), (22, 30), (20, 0)]:
            assert self.record(measure, minutes) == True

        received = MeasureHistory.__init_from_bytes__(self.manager.get_history("sensorId", "temperature").to_bytes())
        assert (received.get_minimum(), received.get_average(), received.get_maximum()) == (18, 20, 22)
        assert (received.measureHistoryUnit, received.measureHistorySourceName, len(received.get_sections())) == ("°C", "name of sensorId", 3)

    def test_functional_change(self):
        assert self.record(18) == True
        history = self.manager.get_history("sensorId", "temperature")
        history.measureHistoryPoints = []
        assert self.get_values(self.manager.get_history("sensorId", "temperature")) == [18]
