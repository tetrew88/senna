"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.networkToolEvents.networkDiscoveryToolEvents.networkDiscoveryToolEvent import *
from classes.tools.networkTools.networkDiscoveryTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkDiscoveryToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkDiscoveryToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkDiscoveryToolEvent
    target = ToolTarget(NetworkDiscoveryTool)
