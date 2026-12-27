"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.networkToolEvents.networkToolEvent import *
from classes.tools.networkTools.networkTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkToolEvent
    target = ToolTarget(NetworkTool)
