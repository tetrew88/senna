"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.networkToolEvents.networkToolEvent import *
from classes.tools.networkTools.networkTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkToolEvent
    target = ToolTarget(NetworkTool)
