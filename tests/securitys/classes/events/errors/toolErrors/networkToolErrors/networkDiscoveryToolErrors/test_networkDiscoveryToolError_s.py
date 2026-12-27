"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.networkToolErrors.networkDiscoveryToolErrors.networkDiscoveryToolError import *
from classes.tools.networkTools.networkDiscoveryTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkDiscoveryToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkDiscoveryToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkDiscoveryToolError
    target = ToolTarget(NetworkDiscoveryTool)
