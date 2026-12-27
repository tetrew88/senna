"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.systemToolError import *
from classes.tools.systemTools.systemTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemToolError
    target = ToolTarget(SystemTool)
