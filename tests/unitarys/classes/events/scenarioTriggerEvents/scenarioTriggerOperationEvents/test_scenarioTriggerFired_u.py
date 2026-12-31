"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerOperationEvents.scenarioTriggerFired import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerFired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerFired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerFired
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerOperationEvent,)
    defaultValues = {
        "scenarioTriggerOperation": "fire",
        "eventType": "scenarioTriggerOperationEvent",
        "event": "scenario trigger fired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger fired event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger fired event"
    }
