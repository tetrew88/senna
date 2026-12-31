"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.scenarioToolEvents.scenarioToolEvent import *
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioToolEvent
    target = ToolTarget(ScenarioTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "scenarioValue": "",
        "scenarioOperation": "",
        "eventType": "scenarioToolEvent",
        "event": "scenario tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario tool event",
        "classDescription": "class contained all basic information/functinality of all scenario tool event of the core"
    }
