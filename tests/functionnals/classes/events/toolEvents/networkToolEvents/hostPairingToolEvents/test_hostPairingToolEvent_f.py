"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.networkToolEvents.hostPairingToolEvents.hostPairingToolEvent import *
from classes.tools.networkTools.hostPairingTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingToolEvent
    target = ToolTarget(HostPairingTool)
