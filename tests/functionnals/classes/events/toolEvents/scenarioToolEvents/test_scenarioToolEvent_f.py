"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.scenarioToolEvents.scenarioToolEvent import *
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioToolEvent
    target = ToolTarget(ScenarioTool)
