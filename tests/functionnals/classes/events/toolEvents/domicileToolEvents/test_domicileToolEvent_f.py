"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.domicileToolEvents.domicileToolEvent import *
from classes.tools.homeAutomationTools.domicileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileToolEvent
    target = ToolTarget(DomicileTool)