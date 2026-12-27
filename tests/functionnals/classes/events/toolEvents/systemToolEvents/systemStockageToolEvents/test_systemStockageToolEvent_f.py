"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.systemStockageToolEvents.systemStockageToolEvent import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageToolEvent
    target = ToolTarget(SystemStockageTool)
