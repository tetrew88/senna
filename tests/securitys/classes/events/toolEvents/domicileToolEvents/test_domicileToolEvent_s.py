"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.domicileToolEvents.domicileToolEvent import *
from classes.tools.homeAutomationTools.domicileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileToolEvent
    target = ToolTarget(DomicileTool)