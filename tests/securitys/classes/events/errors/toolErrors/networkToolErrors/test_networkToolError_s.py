"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.networkToolErrors.networkToolError import *
from classes.tools.networkTools.networkTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkToolError
    target = ToolTarget(NetworkTool)
