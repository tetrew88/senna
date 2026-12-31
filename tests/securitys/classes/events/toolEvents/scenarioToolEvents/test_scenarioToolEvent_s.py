"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.scenarioToolEvents.scenarioToolEvent import *
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioToolEvent
    target = ToolTarget(ScenarioTool)
