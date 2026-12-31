"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerAccessEvents.scenarioTriggerInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerInspected
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "scenarioTriggerAccessEvent",
        "event": "scenario trigger inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger inspected event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger inspected event"
    }
