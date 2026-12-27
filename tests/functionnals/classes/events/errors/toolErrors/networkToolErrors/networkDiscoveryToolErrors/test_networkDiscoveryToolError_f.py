"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.networkToolErrors.networkDiscoveryToolErrors.networkDiscoveryToolError import *
from classes.tools.networkTools.networkDiscoveryTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkDiscoveryToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkDiscoveryToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkDiscoveryToolError
    target = ToolTarget(NetworkDiscoveryTool)
