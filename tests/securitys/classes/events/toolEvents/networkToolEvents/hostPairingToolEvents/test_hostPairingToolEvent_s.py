"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.networkToolEvents.hostPairingToolEvents.hostPairingToolEvent import *
from classes.tools.networkTools.hostPairingTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingToolEvent
    target = ToolTarget(HostPairingTool)
