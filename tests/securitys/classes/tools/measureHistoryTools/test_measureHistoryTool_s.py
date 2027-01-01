"""extra import"""
import unittest

"""core imports"""
from classes.tools.measureHistoryTools.measureHistoryTool import *
from tests.commons.commonToolTests_s import *

class Test_measureHistoryTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryTool

            test list:
                CommonToolTests_s
    """

    coreClass = MeasureHistoryTool

    def setUp(self):
        self.lockedTool = MeasureHistoryTool()
