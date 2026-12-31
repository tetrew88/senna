"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerAccessEvents.scenarioTriggerAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerAccessEvent
    target = ScenarioTriggerTarget()
    mothers = (ClassAccessEvent, ScenarioTriggerEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "scenarioTriggerAccessEvent",
        "event": "scenario trigger access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger access event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger access event"
    }
