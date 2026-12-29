"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.touchToolErrors.touchToolError import *
from classes.tools.touchTools.touchTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_touchToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TouchToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TouchToolError
    target = ToolTarget(TouchTool)
