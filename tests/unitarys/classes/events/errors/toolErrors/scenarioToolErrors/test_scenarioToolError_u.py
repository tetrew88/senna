"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.scenarioToolErrors.scenarioToolError import *
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioToolError
    target = ToolTarget(ScenarioTool)
    mothers = (ScenarioToolEvent, ToolError)
    defaultValues = {
        "scenarioValue": "",
        "scenarioOperation": "",
        "eventType": "scenarioToolError",
        "event": "scenario tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario tool error",
        "classDescription": "class contained all basic information/functinality of all scenario tool error of the core"
    }
