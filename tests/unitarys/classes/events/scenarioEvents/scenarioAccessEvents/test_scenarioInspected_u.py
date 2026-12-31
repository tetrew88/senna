"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioAccessEvents.scenarioInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioInspected
    target = ScenarioTarget()
    mothers = (ScenarioAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "scenarioAccessEvent",
        "event": "scenario inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario inspected event",
        "classDescription": "class contained all basic information/functinality of a scenario inspected event"
    }
