"""extra import"""
import subprocess
import sys
import unittest

"""core imports"""
from classes.graphics.elements.containers.measureHistoryCard import *
from tests.commons.commonElementTests_s import *
from tests.commons.testHelpers.testMeasureHistories import *

class Test_measureHistoryCard_s(MeasureHistoriesTests, CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryCard

            heritage:
                MeasureHistoriesTests
                CommonElementTests_s

            test list (in addition to the inherited tests):
                measures never written in the text
                errors of the program
                independence
    """

    coreClass = MeasureHistoryCard
    values = {"cardTitle": "History"}

    def setUp(self):
        CommonElementTests_s.setUp(self)
        MeasureHistoriesTests.setUp(self)
        self.instance.set_history_manager(self.manager)

    def test_private_measures(self):
        self.record(41.875)
        assert self.instance.show_source("sensorId", "Capteur") == True
        assert "41.87" not in str(self.instance)

    def test_program_error(self):
        # an error in the method of the program does not stop the window
        self.instance.set_place_method(lambda: 1 / 0)
        assert self.instance.show_source("sensorId") == True
        assert [type(error) for error in self.receivedErrors] == [ZeroDivisionError]
        self.receivedErrors.clear()

    def test_independence(self):
        # a program without house can show its own measures
        code = f"import sys; from {MeasureHistoryCard.__module__} import *; print([name for name in sys.modules if name.startswith('classes.homeAutomation')])"
        answer = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=60)
        assert answer.stdout.strip() == "[]"
