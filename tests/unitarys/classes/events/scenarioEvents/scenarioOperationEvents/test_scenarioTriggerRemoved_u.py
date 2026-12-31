"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioTriggerRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerRemoved
    target = ScenarioTarget()
    mothers = (ScenarioOperationEvent,)
    defaultValues = {
        "scenarioTriggerName": "",
        "scenarioOperation": "removeTrigger",
        "eventType": "scenarioOperationEvent",
        "event": "scenario trigger removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger removed event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger removed event"
    }
