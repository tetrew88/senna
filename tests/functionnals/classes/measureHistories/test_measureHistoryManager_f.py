"""extra import"""
import subprocess
import sys
import threading
import unittest

"""core imports"""
from classes.measureHistories.measureHistoryManager import *
from tests.commons.testHelpers.testMeasureHistories import *

class Test_measureHistoryManager_f(MeasureHistoriesTests, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryManager

            heritage:
                MeasureHistoriesTests

            test scenarios:
                1. a sensor measures for two months, the program is stopped, then the curves are read again
                2. a program records while another one reads
                3. several threads record and write at the same time: nothing is lost
                4. the history does not load the home automation
    """

    def test_functional_two_months(self):
        # one measure every half hour
        for number in range(60 * 48):
            self.record(20 + number % 2, number * 30)

        assert self.manager.close() == True
        manager = self.create_history_manager()
        now = datetime.now(timezone.utc)

        for days, pointDuration in [(1, 300), (7, 1800), (30, 7200), (59, 14400)]:
            history = manager.get_history("sensorId", "temperature", now - timedelta(days=days), now)
            assert (history.measureHistoryPointDuration, history.get_minimum(), history.get_maximum()) == (pointDuration, 20, 21)
            assert abs(history.get_average() - 20.5) < 0.05
            assert 40 < history.measureHistoryPointsCount <= 400

    def test_functional_two_programs(self):
        reader = self.create_history_manager()
        assert self.record(20) == True
        assert reader.get_histories() == []
        assert self.manager.save_measures() == True
        assert self.get_values(reader.get_history("sensorId", "temperature")) == [20]

    def test_functional_threads(self):
        def record(number):
            for minutes in range(50):
                self.record(number, minutes * 5, sourceId=str(number))
                self.manager.save_measures()

        threads = [threading.Thread(target=record, args=(number,)) for number in range(4)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert [self.manager.get_history(str(number), "temperature").measureHistoryPointsCount for number in range(4)] == [50] * 4

    def test_functional_without_home_automation(self):
        code = "import sys; import classes.measureHistories.measureHistoryManager; print([name for name in sys.modules if name.startswith('classes.homeAutomation')])"
        result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=60)
        assert result.stdout.strip() == "[]", result.stderr
