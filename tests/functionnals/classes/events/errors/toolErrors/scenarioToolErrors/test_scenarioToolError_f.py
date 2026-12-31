"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.scenarioToolErrors.scenarioToolError import *
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioToolError
    target = ToolTarget(ScenarioTool)
