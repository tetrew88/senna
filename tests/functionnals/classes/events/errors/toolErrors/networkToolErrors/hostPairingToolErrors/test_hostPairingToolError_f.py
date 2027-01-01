"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.networkToolErrors.hostPairingToolErrors.hostPairingToolError import *
from classes.tools.networkTools.hostPairingTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingToolError
    target = ToolTarget(HostPairingTool)
