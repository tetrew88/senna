"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryComparisonEvents.measureHistoryDiffChecked import *
from classes.measureHistories.measureHistory import *
from tests.commons.testHelpers.testMeasureHistories import create_points

class Test_measureHistory_s(unittest.TestCase):
    """
        security testing class of the MeasureHistory

            test list:
                a name can not write a false line in a log
                a locked history does not change
                the measures are never in the text of the class or in a comparison
    """

    def test_security_false_line(self):
        for name in ["measureHistoryType", "measureHistoryUnit", "measureHistorySourceId", "measureHistorySourceName", "measureHistoryPlaceId"]:
            for value in ["a\nERROR false line", "a\r", "a\x1b[31m", "a\u2028b"]:
                with self.assertRaises(TypeError):
                    MeasureHistory(**{name: value})

    def test_security_locked(self):
        history = MeasureHistory(measureHistoryPoints=create_points(1))
        history.measureHistoryPoints.clear()
        assert history.update({"measureHistoryPoints": []}) == history.from_dict(MeasureHistory().to_dict()) == False
        assert history.measureHistoryPointsCount == 1

    def test_security_measures(self):
        history = MeasureHistory(measureHistoryPoints=create_points(41.875))
        event = MeasureHistoryDiffChecked(readOnly=False)
        assert event.compare_instances(history, MeasureHistory(measureHistoryPoints=create_points(41.875, 3))) == True
        assert "41.875" not in str(event) + str(history)
