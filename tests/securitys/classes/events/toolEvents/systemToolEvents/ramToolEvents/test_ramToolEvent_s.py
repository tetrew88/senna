"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.ramToolEvents.ramToolEvent import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamToolEvent
    target = ToolTarget(RamTool)
