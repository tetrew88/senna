"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.scenarioToolErrors.scenarioToolError import *
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioToolError
    target = ToolTarget(ScenarioTool)
