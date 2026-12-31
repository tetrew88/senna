"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerEvent
    target = ScenarioTriggerTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "scenarioTriggerEvent",
        "event": "scenario trigger event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger event",
        "classDescription": "class contained all basic information/functinality of all scenario trigger event of the core"
    }
