"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.measureHistoryToolErrors.measureHistoryToolError import *
from classes.tools.measureHistoryTools.measureHistoryTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureHistoryToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureHistoryToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureHistoryToolError
    target = ToolTarget(MeasureHistoryTool)
