"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.timeToolErrors.timeToolError import *
from classes.tools.timeTools.timeTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_timeToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimeToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimeToolError
    target = ToolTarget(TimeTool)
