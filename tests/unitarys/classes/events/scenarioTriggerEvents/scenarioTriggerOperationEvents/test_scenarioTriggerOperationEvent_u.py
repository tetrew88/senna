"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerOperationEvents.scenarioTriggerOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerOperationEvent
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerEvent,)
    defaultValues = {
        "scenarioTriggerOperation": "",
        "eventType": "scenarioTriggerOperationEvent",
        "event": "scenario trigger operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger operation event",
        "classDescription": "class contained all basic information/functinality of all scenario trigger operation event of the core"
    }
