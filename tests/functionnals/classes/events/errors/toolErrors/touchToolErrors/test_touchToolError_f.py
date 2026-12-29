"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.touchToolErrors.touchToolError import *
from classes.tools.touchTools.touchTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_touchToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TouchToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TouchToolError
    target = ToolTarget(TouchTool)
