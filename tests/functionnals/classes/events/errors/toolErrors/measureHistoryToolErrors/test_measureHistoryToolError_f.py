"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.measureHistoryToolErrors.measureHistoryToolError import *
from classes.tools.measureHistoryTools.measureHistoryTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureHistoryToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureHistoryToolError
    target = ToolTarget(MeasureHistoryTool)
