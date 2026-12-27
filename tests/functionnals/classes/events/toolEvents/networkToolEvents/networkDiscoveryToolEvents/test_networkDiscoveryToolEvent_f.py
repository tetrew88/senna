"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.networkToolEvents.networkDiscoveryToolEvents.networkDiscoveryToolEvent import *
from classes.tools.networkTools.networkDiscoveryTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkDiscoveryToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkDiscoveryToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkDiscoveryToolEvent
    target = ToolTarget(NetworkDiscoveryTool)
