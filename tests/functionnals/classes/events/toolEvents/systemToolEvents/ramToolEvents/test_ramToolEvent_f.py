"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.ramToolEvents.ramToolEvent import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamToolEvent
    target = ToolTarget(RamTool)
