"""extra import"""
import unittest

"""core imports"""
from classes.tools.measureHistoryTools.measureHistoryTool import *
from tests.commons.commonToolTests_f import *

class Test_measureHistoryTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryTool

            test list:
                CommonToolTests_f
    """

    coreClass = MeasureHistoryTool
    baseData = {"id": 1, "toolId": 5, "toolName": "MeasureHistoryTool", "toolVersion": "1.0.0", "toolConfig": {"safe": True}, "readOnly": False}
