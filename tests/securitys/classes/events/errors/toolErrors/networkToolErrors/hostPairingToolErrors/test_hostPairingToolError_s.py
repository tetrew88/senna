"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.networkToolErrors.hostPairingToolErrors.hostPairingToolError import *
from classes.tools.networkTools.hostPairingTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingToolError
    target = ToolTarget(HostPairingTool)
