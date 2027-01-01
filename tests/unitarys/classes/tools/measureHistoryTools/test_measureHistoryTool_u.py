"""extra import"""
import unittest

"""core imports"""
from classes.tools.measureHistoryTools.measureHistoryTool import *
from tests.commons.commonClassTests_u import *

class Test_measureHistoryTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryTool

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                texts
                times
                duration of the points
                points
                sources
    """

    coreClass = MeasureHistoryTool

    def setUp(self):
        self.instance = MeasureHistoryTool(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("measureHistoryTool", "MeasureHistoryTool", True)

        with self.assertRaises(TypeError):
            MeasureHistoryTool(toolName=1)

    def test_texts(self):
        texts = {"Salon": "Salon", "two\nlines": "twolines", "x" * 150: "x" * MAX_MEASURE_HISTORY_TEXT_LENGTH, 5: "", None: ""}
        assert [MeasureHistoryTool.get_clean_text(text) for text in texts] == list(texts.values())

        # always the same identifier, and another one if a value is different
        values = ["temperature", "°C", "sensorId", "roomId"]
        uuids = {MeasureHistoryTool.get_history_uuid(*values), MeasureHistoryTool.get_history_uuid(*values)}
        assert len(uuids) == 1

        for number in range(4):
            uuids.add(MeasureHistoryTool.get_history_uuid(*values[:number], "other", *values[number + 1:]))

        assert len(uuids) == 5

    def test_times(self):
        moment = datetime(2027, 1, 1, 12, 30, 20, 500000, tzinfo=timezone.utc)
        assert MeasureHistoryTool.get_timestamp(moment) == 1798806620
        assert MeasureHistoryTool.get_timestamp(moment.astimezone().replace(tzinfo=None)) == 1798806620
        assert abs(MeasureHistoryTool.get_timestamp() - datetime.now(timezone.utc).timestamp()) < 5
        assert MeasureHistoryTool.get_timestamp("yesterday") is None
        # out of the calendar once in UTC
        assert MeasureHistoryTool.get_timestamp(datetime.max.replace(tzinfo=timezone(-timedelta(hours=5)))) is None
        assert [MeasureHistoryTool.get_point_time(time, 300) for time in [0, 299, 300, 1000]] == [0, 0, 300, 900]

    def test_duration_of_the_points(self):
        now = 1800000000
        durations = {1: 300, 7: 1800, 30: 7200, 365: 86400, 3650: 86400}
        assert [MeasureHistoryTool.choose_point_duration(now - days * 86400, now, now) for days in durations] == list(durations.values())
        # an old period: the points of 5 minutes do not exist anymore
        assert MeasureHistoryTool.choose_point_duration(now - 100 * 86400, now - 99 * 86400, now) == 3600
        assert MeasureHistoryTool.choose_point_duration(MeasureHistoryTool.get_timestamp() - 86400, MeasureHistoryTool.get_timestamp()) == 300

    def test_points(self):
        numbers = MeasureHistoryTool.add_measure(None, 20)
        assert numbers == [20, 1, 20, 20]
        assert MeasureHistoryTool.add_measure(numbers, 23) == [43, 2, 20, 23]
        points = MeasureHistoryTool.gather_points({0: [20, 1, 20, 20]}, {300: [30, 1, 30, 30], 900: [5, 1, 5, 5]}, 900)
        assert points == {0: [50, 2, 20, 30], 900: [5, 1, 5, 5]}
        assert MeasureHistoryTool.build_points({900: [10, 3, 2, 5], 0: [1, 1, 1, 1]}) == [{"time": 0, "value": 1, "minimum": 1, "maximum": 1}, {"time": 900, "value": 3.333, "minimum": 2, "maximum": 5}]

    def test_sources(self):
        # the second source has measured more often: it does not count more
        sources = [{0: [100, 1, 100, 100]}, {0: [600, 3, 150, 250], 300: [200, 1, 200, 200]}]
        assert MeasureHistoryTool.combine_sources(sources, False) == {0: [300, 2, 100, 250], 300: [200, 1, 200, 200]}
        assert MeasureHistoryTool.combine_sources(sources, True) == {0: [300, 1, 250, 350], 300: [200, 1, 200, 200]}
        assert MeasureHistoryTool.combine_sources([], True) == {}
