"""extra import"""
import unittest

"""core imports"""
from classes.measureHistories.measureHistoryManager import *
from tests.commons.testHelpers.testMeasureHistories import *

class Test_measureHistoryManager_s(MeasureHistoriesTests, unittest.TestCase):
    """
        security testing class of the MeasureHistoryManager

            heritage:
                MeasureHistoriesTests

            test list:
                the measures are never in the log or in an event
                an error in the on_event of a mod does not prevent the record
                the name of a device can not write a false line in the log
    """

    def read_log(self):
        with open(os.path.join(self.directory, "measures", MEASURE_HISTORY_LOG_FILE_NAME), encoding="utf-8") as file:
            return file.read()

    def test_security_measures(self):
        assert self.record(41.875) == self.manager.save_measures() == True
        assert self.record(float("inf")) == False
        assert self.manager.remove_source_histories("sensorId") == True
        assert len(self.receivedEvents) >= 4

        for text in [self.read_log()] + [str(event) + str(event.to_dict()) for event in self.receivedEvents]:
            assert "41.875" not in text

    def test_security_crashed_mod(self):
        def on_event(event):
            raise RuntimeError("error of the mod")

        self.manager.on_event = on_event
        assert self.record(20) == self.manager.save_measures() == True
        assert self.get_values(self.manager.get_history("sensorId", "temperature")) == [20]

    def test_security_false_line(self):
        linesCount = len(self.read_log().splitlines())
        assert self.manager.record_measure("sensorId", "temperature", 20, sourceName="Salon\nERROR false line") == True
        assert len(self.read_log().splitlines()) == linesCount + 1
