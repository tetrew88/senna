"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.systemStockageToolEvents.systemStockageToolEvent import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageToolEvent
    target = ToolTarget(SystemStockageTool)
