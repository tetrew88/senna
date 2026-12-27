"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.systemToolError import *
from classes.tools.systemTools.systemTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemToolError
    target = ToolTarget(SystemTool)
