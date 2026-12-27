"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.networkToolErrors.networkToolError import *
from classes.tools.networkTools.networkTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkToolError
    target = ToolTarget(NetworkTool)
