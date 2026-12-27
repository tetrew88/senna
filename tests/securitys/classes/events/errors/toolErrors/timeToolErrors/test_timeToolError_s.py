"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.timeToolErrors.timeToolError import *
from classes.tools.timeTools.timeTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_timeToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimeToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimeToolError
    target = ToolTarget(TimeTool)
